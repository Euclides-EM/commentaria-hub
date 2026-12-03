package service

import (
	"errors"
	"fmt"
	"maps"
	"os"
	"path/filepath"
	"strings"

	"github.com/Euclides-EM/commentaria-hub/ocrflow/internal/diagramcrops"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/internal/model"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/internal/model/titlepage"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/internal/store"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/internal/store/filesys"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/pkg/futils"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/pkg/idgen"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/pkg/search"
	"github.com/samber/lo"
)

// todo: add interfaces to all services

var ErrEditionNotFound = errors.New("edition not found")

const subjectCategoriesFeatureID = "m_classifier"
const editionFeatureFilterPrefix = "feature:"
const shelfmarkPropertiesFilterField = "shelfmarkProperties"

const (
	shelfmarkAvailable             = "shelfmark_available"
	facsimileAvailable             = "facsimile_available"
	copyrightStatusUnknown         = "copyright_status_unknown"
	externalTranscriptionAvailable = "external_transcription_available"
	internalTranscriptionAvailable = "internal_transcription_available"
	externalStructuralMetadata     = "external_structural_metadata_available"
	internalStructuralMetadata     = "internal_structural_metadata_available"
)

type editionFeatureFilter struct {
	matchingEditionIDs map[string]struct{}
	include            bool
}

type Edition struct {
	editionStore           *store.EditionCSV
	facsimileStore         *store.FacsimileSQL
	featureResultStore     *store.FeatureResultSql
	facsimileSvc           *Facsimile
	datasetSvc             *Dataset
	annotationSvc          *Annotation
	fileSysMgt             *filesys.Manager
	facsimilesDiagramsPath string
}

func NewEditionService(editionStore *store.EditionCSV, facsimileStore *store.FacsimileSQL, featureResultStore *store.FeatureResultSql) *Edition {
	return &Edition{
		editionStore:       editionStore,
		facsimileStore:     facsimileStore,
		featureResultStore: featureResultStore,
	}
}

// SetCleanupDeps configures optional services and paths needed for full data
// cleanup when deleting an edition.
func (e *Edition) SetCleanupDeps(facsimileSvc *Facsimile, datasetSvc *Dataset, annotationSvc *Annotation, fileSysMgt *filesys.Manager, facsimilesDiagramsPath string) {
	e.facsimileSvc = facsimileSvc
	e.datasetSvc = datasetSvc
	e.annotationSvc = annotationSvc
	e.fileSysMgt = fileSysMgt
	e.facsimilesDiagramsPath = strings.TrimSpace(facsimilesDiagramsPath)
}

// SearchEditions applies API search filters, including edition feature-backed fields.
func (e *Edition) SearchEditions(query search.Query, offset, limit int) (*model.EditionListResult, error) {
	query.FieldsFilter = maps.Clone(query.FieldsFilter)
	query.FilterIncludes = maps.Clone(query.FilterIncludes)
	shelfmarkPropertyValues := query.FieldsFilter[shelfmarkPropertiesFilterField]
	shelfmarkPropertiesInclude := true
	if configured, exists := query.FilterIncludes[shelfmarkPropertiesFilterField]; exists {
		shelfmarkPropertiesInclude = configured
	}
	delete(query.FieldsFilter, shelfmarkPropertiesFilterField)
	delete(query.FilterIncludes, shelfmarkPropertiesFilterField)
	features := make(map[string][]string)
	featureFilters := make([]editionFeatureFilter, 0)
	for field, allowed := range query.FieldsFilter {
		if !strings.HasPrefix(field, editionFeatureFilterPrefix) || len(allowed) == 0 {
			continue
		}
		featureID := strings.TrimPrefix(field, editionFeatureFilterPrefix)
		if featureID == "" {
			continue
		}

		features[featureID] = allowed

		matchingIDs, err := e.featureResultStore.ListEditionIDsByFeatureValues(featureID, allowed)
		if err != nil {
			return nil, fmt.Errorf("filter editions by feature %q: %w", featureID, err)
		}
		include := true
		if configured, exists := query.FilterIncludes[field]; exists {
			include = configured
		}
		featureFilters = append(featureFilters, editionFeatureFilter{
			matchingEditionIDs: matchingIDs,
			include:            include,
		})
		delete(query.FieldsFilter, field)
		delete(query.FilterIncludes, field)
	}

	baseFilter := query.FilterFunc()
	filter := func(value any) bool {
		if !baseFilter(value) {
			return false
		}
		edition, ok := value.(*model.Edition)
		if !ok {
			return false
		}
		if len(shelfmarkPropertyValues) > 0 && editionHasAnyShelfmarkProperty(edition, shelfmarkPropertyValues) != shelfmarkPropertiesInclude {
			return false
		}
		for _, featureFilter := range featureFilters {
			_, matched := featureFilter.matchingEditionIDs[edition.Key]
			if matched != featureFilter.include {
				return false
			}
		}
		return true
	}

	items, total, err := e.editionStore.ListEditions(filter, query.OrderByFunc(), offset, limit)
	if err != nil {
		return nil, fmt.Errorf("failed to list editions from store: %w", err)
	}
	if err := e.addSubjectCategories(items); err != nil {
		return nil, err
	}
	return &model.EditionListResult{Items: items, Total: total, Offset: offset, Limit: limit}, nil
}

func editionHasAnyShelfmarkProperty(edition *model.Edition, allowed []string) bool {
	for _, property := range allowed {
		switch property {
		case copyrightStatusUnknown:
			if len(edition.Shelfmarks) > 0 && lo.EveryBy(edition.Shelfmarks, func(shelfmark model.EditionShelfmark) bool {
				return strings.TrimSpace(shelfmark.Copyright) == ""
			}) {
				return true
			}
		default:
			for _, shelfmark := range edition.Shelfmarks {
				switch property {
				case shelfmarkAvailable:
					if strings.TrimSpace(shelfmark.Shelfmark) != "" {
						return true
					}
				case facsimileAvailable:
					if strings.TrimSpace(shelfmark.Scan) != "" {
						return true
					}
				case externalTranscriptionAvailable:
					if shelfmark.TranscriptionAvailable == model.EditionShelfmarkTranscriptionExternal {
						return true
					}
				case internalTranscriptionAvailable:
					if shelfmark.TranscriptionAvailable == model.EditionShelfmarkTranscriptionInternal {
						return true
					}
				case externalStructuralMetadata:
					if shelfmark.StructuralMetadataAvailable == model.EditionShelfmarkStructuralMetadataAvailabilityExternal {
						return true
					}
				case internalStructuralMetadata:
					if shelfmark.StructuralMetadataAvailable == model.EditionShelfmarkStructuralMetadataAvailabilityInternal {
						return true
					}
				}
			}
		}
	}
	return false
}

func (e *Edition) ListEditions(filter func(e any) bool, orderBy func(e1, e2 any) int, offset, limit int) (*model.EditionListResult, error) {
	items, total, err := e.editionStore.ListEditions(filter, orderBy, offset, limit)
	if err != nil {
		return nil, err
	}
	if err := e.addSubjectCategories(items); err != nil {
		return nil, err
	}
	return &model.EditionListResult{Items: items, Total: total, Offset: offset, Limit: limit}, nil
}

func (e *Edition) addSubjectCategories(editions []*model.Edition) error {
	if e.featureResultStore == nil {
		return nil
	}
	keys := lo.Map(editions, func(edition *model.Edition, _ int) string { return edition.Key })
	valuesByEdition, err := e.featureResultStore.ListEditionFeatureValues(subjectCategoriesFeatureID, keys)
	if err != nil {
		return fmt.Errorf("failed to load edition subject categories: %w", err)
	}
	for _, edition := range editions {
		edition.SubjectCategories = parseSubjectCategories(valuesByEdition[edition.Key])
	}
	return nil
}

func parseSubjectCategories(values []string) []model.EditionSubjectCategory {
	categories := make([]model.EditionSubjectCategory, 0, len(values))
	for _, value := range values {
		category, classification, found := strings.Cut(value, "::")
		if !found {
			continue
		}
		categories = append(categories, model.EditionSubjectCategory{
			Category:       category,
			Classification: classification,
		})
	}
	return categories
}

func (e *Edition) ListAllEditions() ([]*model.Edition, error) {
	const pageSize = 5000
	all := make([]*model.Edition, 0, pageSize)
	for offset := 0; ; offset += pageSize {
		page, err := e.ListEditions(nil, nil, offset, pageSize)
		if err != nil {
			return nil, err
		}
		all = append(all, page.Items...)
		if len(page.Items) < pageSize || len(all) >= page.Total {
			return all, nil
		}
	}
}

func (e *Edition) CreateEdition(ed *model.Edition, login string) (*model.Edition, error) {
	if ed.Key == "" {
		ed.Key = idgen.GenerateID("ed")
	}
	existing, err := e.GetEditionByID(ed.Key)
	if err != nil && !errors.Is(err, ErrEditionNotFound) {
		return nil, fmt.Errorf("failed to check for existing edition: %w", err)
	}
	if existing != nil {
		return nil, fmt.Errorf("edition with key %s already exists", ed.Key)
	}
	if err := e.editionStore.UpsertEdition(ed, login); err != nil {
		return nil, fmt.Errorf("failed to create edition: %w", err)
	}
	return e.GetEditionByID(ed.Key)
}

func (e *Edition) UpdateEdition(m *model.Edition, login string) (*model.Edition, error) {
	// Check if edition exists
	existing, err := e.GetEditionByID(m.Key)
	if err != nil {
		return nil, fmt.Errorf("failed to check for existing edition: %w", err)
	}
	if existing == nil {
		return nil, fmt.Errorf("%w: edition with key %s does not exist", ErrEditionNotFound, m.Key)
	}
	if err := e.editionStore.UpsertEdition(m, login); err != nil {
		return nil, fmt.Errorf("failed to update edition: %w", err)
	}
	return e.GetEditionByID(m.Key)
}

func (e *Edition) UpdateNotes(key, note string) (*model.Edition, error) {
	if err := e.editionStore.UpdateNotes(key, note); err != nil {
		return nil, fmt.Errorf("failed to update notes for edition %s: %w", key, err)
	}
	return e.GetEditionByID(key)
}

func (e *Edition) GetEditionByID(key string) (*model.Edition, error) {
	ed, err := e.editionStore.GetEditionByID(key)
	if err != nil {
		return nil, fmt.Errorf("failed to get edition by ID: %w", err)
	}
	if ed == nil {
		return nil, fmt.Errorf("%w: edition with key %s does not exist", ErrEditionNotFound, key)
	}
	if err := e.addSubjectCategories([]*model.Edition{ed}); err != nil {
		return nil, err
	}
	return ed, nil
}

func (e *Edition) DeleteEdition(key string) error {
	// Check if edition exists
	existing, err := e.GetEditionByID(key)
	if err != nil {
		return fmt.Errorf("failed to check for existing edition: %w", err)
	}
	if existing == nil {
		return fmt.Errorf("%w: edition with key %s does not exist", ErrEditionNotFound, key)
	}

	editionImageNames := collectEditionImageBasenames(existing)
	otherEditionImageNames, err := e.editionStore.OtherEditionReferencedImageBasenames(key)
	if err != nil {
		return fmt.Errorf("failed to check image references for other editions: %w", err)
	}

	// Delete associated datasets and facsimiles (including local PDFs and dataset files).
	var facs []*model.Facsimile
	if e.facsimileStore != nil {
		facs, err = e.facsimileStore.ListFacsimiles([]string{key})
		if err != nil {
			return fmt.Errorf("failed to list facsimiles for edition %s: %w", key, err)
		}
	}
	facIDs := make(map[string]struct{}, len(facs))
	for _, fac := range facs {
		if fac != nil && fac.ID != "" {
			facIDs[fac.ID] = struct{}{}
		}
	}
	if e.datasetSvc != nil {
		datasets, err := e.datasetSvc.List(nil, nil)
		if err != nil {
			return fmt.Errorf("failed to list datasets for edition %s: %w", key, err)
		}
		for _, ds := range datasets {
			if ds == nil || ds.ID == titlepage.DatasetID {
				continue
			}
			_, linkedByFacsimile := facIDs[ds.FacsimileID]
			if ds.EditionID != key && !linkedByFacsimile {
				continue
			}
			if err := e.datasetSvc.Delete(ds.ID); err != nil {
				return fmt.Errorf("failed to delete dataset %s for edition %s: %w", ds.ID, key, err)
			}
		}
	}
	for _, fac := range facs {
		if fac == nil {
			continue
		}
		if e.facsimileSvc != nil {
			if err := e.facsimileSvc.DeleteFacsimile(fac.ID); err != nil {
				return fmt.Errorf("failed to delete facsimile %s for edition %s: %w", fac.ID, key, err)
			}
		} else if e.facsimileStore != nil {
			if err := e.facsimileStore.DeleteFacsimile(fac.ID); err != nil {
				return fmt.Errorf("failed to delete facsimile %s for edition %s: %w", fac.ID, key, err)
			}
		}
	}

	if e.fileSysMgt != nil {
		if err := e.deleteEditionTPSImages(key, editionImageNames, otherEditionImageNames); err != nil {
			return fmt.Errorf("failed to delete TPS images for edition %s: %w", key, err)
		}
	}

	var diagramsLocalDir string
	if e.fileSysMgt != nil {
		diagramsLocalDir = filepath.Dir(e.fileSysMgt.DiagramCropsMetadataFile(key))
	}
	if diagramsLocalDir != "" || e.facsimilesDiagramsPath != "" {
		if err := diagramcrops.DeleteEditionData(e.facsimilesDiagramsPath, diagramsLocalDir, key); err != nil {
			return fmt.Errorf("failed to delete diagram data for edition %s: %w", key, err)
		}
	}

	if e.featureResultStore != nil {
		if err := e.featureResultStore.DeleteByEditionID(key); err != nil {
			return fmt.Errorf("failed to delete edition feature results for %s: %w", key, err)
		}
		if err := e.featureResultStore.DeleteByDatasetPageKey(titlepage.DatasetID, key); err != nil {
			return fmt.Errorf("failed to delete TPS feature results for %s: %w", key, err)
		}
	}

	if e.annotationSvc != nil {
		if err := e.removeEditionFromTPSAnnotations(key); err != nil {
			return fmt.Errorf("failed to update TPS annotations for deleted edition %s: %w", key, err)
		}
	}

	// Delete edition CSV entries and cache
	if err := e.editionStore.DeleteEdition(key); err != nil {
		return fmt.Errorf("failed to delete edition %s: %w", key, err)
	}
	return nil
}

func collectEditionImageBasenames(ed *model.Edition) map[string]struct{} {
	names := make(map[string]struct{})
	if ed == nil {
		return names
	}
	for _, sh := range ed.Shelfmarks {
		for _, img := range []string{sh.TitlePageImg, sh.FrontispieceImg} {
			if base := futils.SafeBase(img); base != "" && base != ".." {
				names[base] = struct{}{}
			}
		}
	}
	for _, ve := range ed.VisualElements {
		for _, ex := range ve.Examples {
			if base := futils.SafeBase(ex.Img); base != "" && base != ".." {
				names[base] = struct{}{}
			}
		}
	}
	return names
}

func (e *Edition) deleteEditionTPSImages(key string, editionImages, otherEditionImages map[string]struct{}) error {
	tpsImgsDir := e.fileSysMgt.DatasetImagesDirByID(titlepage.DatasetID)
	entries, err := os.ReadDir(tpsImgsDir)
	if err != nil {
		if os.IsNotExist(err) {
			return nil
		}
		return fmt.Errorf("read TPS images dir %s: %w", tpsImgsDir, err)
	}

	candidates := make(map[string]struct{}, len(editionImages))
	for name := range editionImages {
		if _, shared := otherEditionImages[name]; !shared {
			candidates[name] = struct{}{}
		}
	}
	for _, entry := range entries {
		if entry.IsDir() || !futils.IsImageFile(entry.Name()) {
			continue
		}
		if _, shared := otherEditionImages[entry.Name()]; shared {
			continue
		}
		if tpsImageMatchesEditionKey(entry.Name(), key) {
			candidates[entry.Name()] = struct{}{}
		}
	}

	for name := range candidates {
		imgPath, err := futils.SafeJoin(tpsImgsDir, name)
		if err != nil {
			return fmt.Errorf("resolve TPS image path %s: %w", name, err)
		}
		if err := os.Remove(imgPath); err != nil && !os.IsNotExist(err) {
			return fmt.Errorf("delete TPS image %s: %w", imgPath, err)
		}
		for _, variant := range []model.ImageVariant{model.ImageVariantPreview, model.ImageVariantThumb} {
			variantPath := e.fileSysMgt.DatasetImageVariantPathByID(titlepage.DatasetID, string(variant), name)
			if err := os.Remove(variantPath); err != nil && !os.IsNotExist(err) {
				return fmt.Errorf("delete TPS image variant %s: %w", variantPath, err)
			}
		}
	}
	return nil
}

func tpsImageMatchesEditionKey(filename, editionKey string) bool {
	if editionKey == "" {
		return false
	}
	stem := strings.TrimSuffix(filename, filepath.Ext(filename))
	lowerStem := strings.ToLower(stem)
	lowerKey := strings.ToLower(editionKey)
	if !strings.HasPrefix(lowerStem, lowerKey+"_") {
		return false
	}
	rest := lowerStem[len(lowerKey)+1:]
	for _, kind := range []string{"tp", "frontispiece", "front"} {
		if rest == kind || strings.HasPrefix(rest, kind+"_") {
			return true
		}
	}
	return false
}

func (e *Edition) removeEditionFromTPSAnnotations(key string) error {
	anns, err := e.annotationSvc.ListAnnotations(titlepage.DatasetID)
	if err != nil {
		return err
	}
	for _, ann := range anns {
		if ann == nil || strings.TrimSpace(ann.Pages) == "" {
			continue
		}
		parts := strings.Split(ann.Pages, ",")
		kept := make([]string, 0, len(parts))
		changed := false
		for _, p := range parts {
			trimmed := strings.TrimSpace(p)
			if trimmed == "" {
				continue
			}
			if trimmed == key {
				changed = true
				continue
			}
			kept = append(kept, trimmed)
		}
		if !changed {
			continue
		}
		ann.Pages = strings.Join(kept, ",")
		if _, err := e.annotationSvc.Update(titlepage.DatasetID, ann.ID, ann); err != nil {
			return err
		}
	}
	return nil
}
