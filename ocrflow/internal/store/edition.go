package store

import (
	"crypto/sha1"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"log"
	"math/rand"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"time"

	"github.com/Euclides-EM/commentaria-hub/ocrflow/internal/diagramcrops"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/internal/model"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/pkg/cache"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/pkg/csv"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/pkg/formatcov"
	"github.com/Euclides-EM/commentaria-hub/ocrflow/pkg/futils"
	"github.com/samber/lo"
)

type EditionCSV struct {
	itemsMetadataDir string
	cacheStore       *cache.Cache
	onDelete         func(key string)
}

const (
	relItemsManuscript  = "items_manuscript.csv"
	relItemsPrint       = "items_print.csv"
	relMDManuscript     = "metadata_elements_manuscripts.csv"
	relMDPrint          = "metadata_elements_print.csv"
	relTranscriptions   = "paratext_transcriptions.csv"
	relShelfmarks       = "shelfmarks.csv"
	relTranslations     = "translations.csv"
	relCorpuses         = "corpuses.csv"
	relBibliography     = "bibliography.csv"
	relReviews          = "reviews.csv"
	relClusters         = "clusters.csv"
	relClusterItems     = "cluster_items.csv"
	relVisualElements   = "visual_elements.csv"
	relVisualElementsEx = "visual_elements_examples.csv"
	relLocators         = "locators.csv"
	relTitlePage        = "title_page.csv"
	relFrontispiece     = "frontispiece.csv"
	relDottedLines      = "dotted_lines.csv"
	relMentions         = "mentions.csv"
	relConnections      = "connections.csv"
	relDiagramDirs      = "diagram-directories.json"
)

var (
	cacheWarmupError = fmt.Errorf("try again in a few moments when cache warmup is complete")
)

func NewEditionCSV(itemsMetadataDir string, onDelete func(key string)) *EditionCSV {
	return &EditionCSV{
		itemsMetadataDir: itemsMetadataDir,
		cacheStore:       cache.NewCache(),
		onDelete:         onDelete,
	}
}

func (s *EditionCSV) WarmCache() error {
	return s.cacheStore.Warmup(func() (map[string]interface{}, error) {
		m, err := s.LoadAllEditions()
		if err != nil {
			return nil, err
		}
		return lo.MapValues(m, func(ed *model.Edition, _ string) any {
			return ed
		}), nil
	})
}

func (s *EditionCSV) csvPath(rel string) string {
	return filepath.Join(s.itemsMetadataDir, rel)
}

// UpdateNotes updates the notes field for the given key in items_print.csv.
func (s *EditionCSV) UpdateNotes(key, note string) error {
	if !s.cacheStore.IsWarm() {
		return cacheWarmupError
	}
	header, rows, err := csv.LoadCSVRecords(s.csvPath(relItemsPrint))
	if err != nil {
		return err
	}
	found := false
	for i, r := range rows {
		if r["key"] == key {
			rows[i]["notes"] = note
			found = true
			break
		}
	}
	if !found {
		return fmt.Errorf("item with key %s not found", key)
	}
	if err := csv.SaveCSVRecords(s.csvPath(relItemsPrint), header, rows); err != nil {
		return fmt.Errorf("error saving updated notes: %w", err)
	}
	loaded, err := s.loadEditionByKey(key)
	if err != nil {
		return fmt.Errorf("error reloading edition after notes update: %w", err)
	}
	s.cacheStore.Set(key, loaded)
	return nil
}

func (s *EditionCSV) UpsertEdition(ed *model.Edition, user string) error {
	if !s.cacheStore.IsWarm() {
		return cacheWarmupError
	}
	if ed.IsManuscript {
		if err := s.upsertManuscript(ed); err != nil {
			return err
		}
	} else {
		if err := s.upsertPrint(ed); err != nil {
			return err
		}
	}
	if err := s.upsertShelfmarks(ed); err != nil {
		return err
	}
	if err := s.upsertTranslations(ed); err != nil {
		return err
	}
	if len(ed.Corpus) > 0 {
		if err := csv.UpsertRow(s.csvPath(relCorpuses), "key", ed.Key, map[string]string{
			"key":   ed.Key,
			"study": strings.Join(ed.Corpus, ", "),
		}); err != nil {
			return err
		}
	}
	if err := s.upsertBibliography(ed); err != nil {
		return err
	}
	if err := s.upsertClusters(ed); err != nil {
		return err
	}
	if err := s.upsertVisualElements(ed); err != nil {
		return err
	}
	if ed.Verified {
		if err := csv.UpsertRowWithOptions(s.csvPath(relReviews), "key", ed.Key, map[string]string{
			"key":        ed.Key,
			"researcher": user,
			"timestamp":  time.Now().UTC().Format(time.RFC3339),
		}, csv.IgnoreDuplicatesOptions()); err != nil {
			return fmt.Errorf("error upserting review: %w", err)
		}
	}
	loaded, err := s.loadEditionByKey(ed.Key)
	if err != nil {
		return fmt.Errorf("error reloading edition after notes update: %w", err)
	}
	s.cacheStore.Set(ed.Key, loaded)
	return nil
}

func (s *EditionCSV) upsertManuscript(ed *model.Edition) error {
	row := map[string]string{
		"key":                ed.Key,
		"short_title":        ed.ShortTitle,
		"short_title_source": ed.ShortTitleSource,
		"year_from":          formatcov.IntPtrToStr(ed.ManuscriptYearFrom),
		"year_to":            formatcov.IntPtrToStr(ed.ManuscriptYearTo),
		"notes":              ed.Notes,
		"has_diagrams":       formatcov.BoolPtrToStr(ed.HasDiagrams),
	}
	if err := csv.UpsertRow(s.csvPath(relItemsManuscript), "key", ed.Key, row); err != nil {
		return fmt.Errorf("error upserting manuscript item: %w", err)
	}
	if ed.IsElements {
		sub := ""
		if ed.ManuscriptSubclass != nil {
			sub = *ed.ManuscriptSubclass
		}
		if err := csv.UpsertRow(s.csvPath(relMDManuscript), "key", ed.Key, map[string]string{
			"key":            ed.Key,
			"class":          ed.ManuscriptClass,
			"subclass":       sub,
			"elements_books": formatcov.IntsToCompressedStr(ed.Books),
		}); err != nil {
			return fmt.Errorf("error upserting manuscript metadata: %w", err)
		}
	}
	return nil
}

func (s *EditionCSV) upsertPrint(ed *model.Edition) error {
	langs := make([]string, len(ed.Languages))
	for i, l := range ed.Languages {
		langs[i] = strings.ToUpper(l)
	}
	row := map[string]string{
		"key":                ed.Key,
		"city":               strings.Join(ed.Cities, ", "),
		"short_title":        ed.ShortTitle,
		"short_title_source": ed.ShortTitleSource,
		"year":               formatcov.PtrToStr(ed.Year),
		"language":           strings.Join(langs, ", "),
		"author_or_editor":   strings.Join(ed.Editor, ", "),
		"publisher":          strings.Join(ed.Publisher, ", "),
		"format":             formatcov.IntPtrToStr(ed.Format),
		"volumes":            formatcov.IntPtrToStr(ed.Volumes),
		"ustc_id":            formatcov.PtrToStr(ed.USTCId),
		"notes":              ed.Notes,
		"has_diagrams":       formatcov.BoolPtrToStr(ed.HasDiagrams),
	}
	if err := csv.UpsertRow(s.csvPath(relItemsPrint), "key", ed.Key, row); err != nil {
		return fmt.Errorf("error upserting print item: %w", err)
	}
	if ed.IsElements {
		if err := csv.UpsertRow(s.csvPath(relMDPrint), "key", ed.Key, map[string]string{
			"key":                      ed.Key,
			"elements_books":           formatcov.IntsToCompressedStr(ed.Books),
			"additional_content":       strings.Join(ed.AdditionalContent, ", "),
			"wardhaugh_classification": ed.WardhaughClassification,
		}); err != nil {
			return fmt.Errorf("error upserting print metadata: %w", err)
		}
	}
	if err := csv.UpsertRow(s.csvPath(relTranscriptions), "key", ed.Key, map[string]string{
		"key":          ed.Key,
		"colophon":     formatcov.PtrToStr(ed.Colophon),
		"frontispiece": formatcov.PtrToStr(ed.Frontispiece),
		"imprint":      formatcov.PtrToStr(ed.Imprint),
		"title":        formatcov.PtrToStr(ed.Title),
	}); err != nil {
		return fmt.Errorf("error upserting transcriptions: %w", err)
	}
	return nil
}

func editionShelfmarkTranscriptionAvailability(value string) model.EditionShelfmarkTranscriptionAvailability {
	if value == "" {
		return model.EditionShelfmarkTranscriptionNone
	}
	return model.EditionShelfmarkTranscriptionAvailability(value)
}

func editionShelfmarkStructuralMetadataAvailability(value string) model.EditionShelfmarkStructuralMetadataAvailability {
	if value == "" {
		return model.EditionShelfmarkStructuralMetadataAvailabilityNone
	}
	return model.EditionShelfmarkStructuralMetadataAvailability(value)
}

func (s *EditionCSV) upsertShelfmarks(ed *model.Edition) error {
	var rows []map[string]string
	for _, sh := range ed.Shelfmarks {
		sh.EditionID = ed.Key
		rows = append(rows, shelfmarkToCSVRow(&sh))
	}
	if len(rows) == 0 {
		return nil
	}
	if err := csv.ReplaceRowsForKey(s.csvPath(relShelfmarks), "key", ed.Key, rows); err != nil {
		return fmt.Errorf("error upserting shelfmarks: %w", err)
	}
	return nil
}

func shelfmarkToCSVRow(sh *model.EditionShelfmark) map[string]string {
	vol := ""
	if sh.Volume != nil {
		vol = strconv.Itoa(*sh.Volume)
	}
	transcriptionAvailable := sh.TranscriptionAvailable
	if transcriptionAvailable == "" {
		transcriptionAvailable = model.EditionShelfmarkTranscriptionNone
	}
	structuralMetadataAvailable := sh.StructuralMetadataAvailable
	if structuralMetadataAvailable == "" {
		structuralMetadataAvailable = model.EditionShelfmarkStructuralMetadataAvailabilityNone
	}
	id := sh.ID
	if id == "" {
		id = deterministicShelfmarkID(sh.EditionID, map[string]string{
			"volume":     vol,
			"scan":       sh.Scan,
			"shelf_mark": sh.Shelfmark,
		})
	}
	return map[string]string{
		"id":                            id,
		"key":                           sh.EditionID,
		"volume":                        vol,
		"scan":                          sh.Scan,
		"title_page_img":                futils.SafeBase(sh.TitlePageImg),
		"frontispiece_img":              futils.SafeBase(sh.FrontispieceImg),
		"annotations":                   sh.Annotations,
		"shelf_mark":                    sh.Shelfmark,
		"copyright":                     sh.Copyright,
		"transcription_available":       string(transcriptionAvailable),
		"structural_metadata_available": string(structuralMetadataAvailable),
		"note":                          sh.Note,
	}
}

func shelfmarkFromCSVRow(r map[string]string) *model.EditionShelfmark {
	vol := formatcov.IntOpt(r["volume"])
	key := r["key"]
	id := r["id"]
	if id == "" {
		id = deterministicShelfmarkID(key, r)
	}
	return &model.EditionShelfmark{
		ID:                          id,
		EditionID:                   key,
		Volume:                      vol,
		Scan:                        r["scan"],
		Shelfmark:                   r["shelf_mark"],
		TitlePageImg:                r["title_page_img"],
		FrontispieceImg:             r["frontispiece_img"],
		Annotations:                 r["annotations"],
		Copyright:                   r["copyright"],
		TranscriptionAvailable:      editionShelfmarkTranscriptionAvailability(r["transcription_available"]),
		StructuralMetadataAvailable: editionShelfmarkStructuralMetadataAvailability(r["structural_metadata_available"]),
		Note:                        r["note"],
	}
}

func deterministicShelfmarkID(editionID string, r map[string]string) string {
	h := sha1.Sum([]byte(strings.Join([]string{
		editionID,
		r["volume"],
		r["scan"],
		r["shelf_mark"],
	}, "\x00")))
	return "shm_" + hex.EncodeToString(h[:])[:12]
}

func (s *EditionCSV) ListShelfmarks(editionIDs []string) ([]*model.EditionShelfmark, error) {
	_, rows, err := csv.LoadCSVRecords(s.csvPath(relShelfmarks))
	if err != nil {
		return nil, err
	}
	allowed := lo.SliceToMap(editionIDs, func(id string) (string, struct{}) { return id, struct{}{} })
	out := []*model.EditionShelfmark{}
	for _, row := range rows {
		if len(allowed) > 0 {
			if _, ok := allowed[row["key"]]; !ok {
				continue
			}
		}
		out = append(out, shelfmarkFromCSVRow(row))
	}
	return out, nil
}

func (s *EditionCSV) GetShelfmark(editionID, shelfmarkID string) (*model.EditionShelfmark, error) {
	shelfmarks, err := s.ListShelfmarks([]string{editionID})
	if err != nil {
		return nil, err
	}
	for _, sh := range shelfmarks {
		if sh.ID == shelfmarkID {
			return sh, nil
		}
	}
	return nil, nil
}

func (s *EditionCSV) UpsertShelfmark(editionID string, sh *model.EditionShelfmark) (*model.EditionShelfmark, error) {
	header, rows, err := csv.LoadCSVRecords(s.csvPath(relShelfmarks))
	if err != nil {
		return nil, err
	}
	sh.EditionID = editionID
	if sh.ID == "" {
		sh.ID = deterministicShelfmarkID(editionID, shelfmarkToCSVRow(sh))
	}
	row := shelfmarkToCSVRow(sh)
	updated := false
	for i, existing := range rows {
		if existing["key"] != editionID {
			continue
		}
		if shelfmarkFromCSVRow(existing).ID == sh.ID {
			rows[i] = row
			updated = true
			break
		}
	}
	if !updated {
		rows = append(rows, row)
	}
	if err := csv.SaveCSVRecords(s.csvPath(relShelfmarks), header, rows); err != nil {
		return nil, err
	}
	loaded, err := s.loadEditionByKey(editionID)
	if err != nil {
		return nil, fmt.Errorf("error reloading edition after shelfmark update: %w", err)
	}
	if loaded != nil {
		s.cacheStore.Set(editionID, loaded)
	}
	return s.GetShelfmark(editionID, sh.ID)
}

func (s *EditionCSV) DeleteShelfmark(editionID, shelfmarkID string) error {
	header, rows, err := csv.LoadCSVRecords(s.csvPath(relShelfmarks))
	if err != nil {
		return err
	}
	out := rows[:0]
	for _, row := range rows {
		if row["key"] == editionID && shelfmarkFromCSVRow(row).ID == shelfmarkID {
			continue
		}
		out = append(out, row)
	}
	if err := csv.SaveCSVRecords(s.csvPath(relShelfmarks), header, out); err != nil {
		return err
	}
	loaded, err := s.loadEditionByKey(editionID)
	if err != nil {
		return fmt.Errorf("error reloading edition after shelfmark delete: %w", err)
	}
	if loaded != nil {
		s.cacheStore.Set(editionID, loaded)
	}
	return nil
}

func (s *EditionCSV) upsertTranslations(ed *model.Edition) error {
	if ed.IsManuscript {
		return nil
	}
	var rows []map[string]string
	for _, pair := range []struct{ field, value *string }{
		{formatcov.StrToPtr("title"), ed.TitleEN},
		{formatcov.StrToPtr("imprint"), ed.ImprintEN},
		{formatcov.StrToPtr("colophon"), ed.ColophonEN},
		{formatcov.StrToPtr("frontispiece"), ed.FrontispieceEN},
	} {
		if pair.value != nil && *pair.value != "" {
			rows = append(rows, map[string]string{
				"key":    ed.Key,
				"field":  *pair.field,
				"en":     *pair.value,
				"source": "",
			})
		}
	}
	if len(rows) == 0 {
		return nil
	}
	if err := csv.BatchUpsertRows(s.csvPath(relTranslations), "key", "field", rows); err != nil {
		return fmt.Errorf("error upserting translations: %w", err)
	}
	return nil
}

func (s *EditionCSV) upsertBibliography(ed *model.Edition) error {
	var rows []map[string]string
	for _, c := range ed.Bibliography {
		rows = append(rows, map[string]string{"key": ed.Key, "citation": c})
	}
	if len(rows) == 0 {
		return nil
	}
	if err := csv.ReplaceRowsForKey(s.csvPath(relBibliography), "key", ed.Key, rows); err != nil {
		fmt.Printf("error upserting bibliography: %v\n", err)
	}
	return nil
}

func (s *EditionCSV) upsertClusters(ed *model.Edition) error {
	if err := csv.DeleteRows(s.csvPath(relClusterItems), "item_key", ed.Key); err != nil {
		return fmt.Errorf("error clearing existing cluster items: %w", err)
	}
	if ed.ReprintOf == nil || strings.TrimSpace(*ed.ReprintOf) == "" {
		return nil
	}
	parentKey := strings.TrimSpace(*ed.ReprintOf)
	_, clusterItems, _ := csv.LoadCSVRecords(s.csvPath(relClusterItems))
	var parentClusterKey string
	for _, ci := range clusterItems {
		if ci["item_key"] == parentKey {
			parentClusterKey = ci["cluster_key"]
			break
		}
	}
	if parentClusterKey != "" {
		// add current to existing cluster
		found := false
		for _, ci := range clusterItems {
			if ci["item_key"] == ed.Key {
				found = true
				break
			}
		}
		if !found {
			composite := parentClusterKey + "_" + ed.Key
			if err := csv.UpsertRow(s.csvPath(relClusterItems), "key", composite, map[string]string{
				"key":         composite,
				"cluster_key": parentClusterKey,
				"item_key":    ed.Key,
			}); err != nil {
				return fmt.Errorf("error upserting cluster: %w", err)
			}
		}
		return nil
	}
	clusterKey := strings.ToUpper(fmt.Sprintf("%x", rand.Int63())[:6])
	if err := csv.UpsertRow(s.csvPath(relClusters), "key", clusterKey, map[string]string{"key": clusterKey, "type": "reprint"}); err != nil {
		return fmt.Errorf("error upserting cluster: %w", err)
	}
	if err := csv.UpsertRow(s.csvPath(relClusterItems), "key", clusterKey+"_"+parentKey, map[string]string{
		"key":         clusterKey + "_" + parentKey,
		"cluster_key": clusterKey,
		"item_key":    parentKey,
	}); err != nil {
		return fmt.Errorf("error upserting cluster item: %w", err)
	}
	if err := csv.UpsertRow(s.csvPath(relClusterItems), "key", clusterKey+"_"+ed.Key, map[string]string{
		"key":         clusterKey + "_" + ed.Key,
		"cluster_key": clusterKey,
		"item_key":    ed.Key,
	}); err != nil {
		return fmt.Errorf("error upserting cluster item: %w", err)
	}
	return nil

}

func (s *EditionCSV) upsertVisualElements(ed *model.Edition) error {
	if len(ed.VisualElements) == 0 {
		return nil
	}
	// Upsert locators
	for _, ve := range ed.VisualElements {
		if ve.Locator != nil {
			if err := csv.UpsertRow(s.csvPath(relLocators), "key", ve.Locator.Key, locatorRow(ve.Locator)); err != nil {
				return fmt.Errorf("error upserting locator: %w", err)
			}
		}
		for _, ex := range ve.Examples {
			if ex.Locator != nil {
				if err := csv.UpsertRow(s.csvPath(relLocators), "key", ex.Locator.Key, locatorRow(ex.Locator)); err != nil {
					return fmt.Errorf("error upserting locator: %w", err)
				}
			}
		}
	}
	var veRows []map[string]string
	var exRows []map[string]string
	for _, ve := range ed.VisualElements {
		locKey := ""
		if ve.Locator != nil {
			locKey = ve.Locator.Key
		}
		veRows = append(veRows, map[string]string{
			"key":                 ed.Key,
			"visual_element_type": ve.VisualElementType,
			"locator_type":        ve.LocatorType,
			"locator_key":         locKey,
			"notes":               ve.Notes,
		})
		for _, ex := range ve.Examples {
			exLocKey := ""
			if ex.Locator != nil {
				exLocKey = ex.Locator.Key
			}
			exRows = append(exRows, map[string]string{
				"key":         ed.Key,
				"path":        ex.Img,
				"locator_key": exLocKey,
			})
		}
	}
	if err := csv.ReplaceRowsForKey(s.csvPath(relVisualElements), "key", ed.Key, veRows); err != nil {
		return fmt.Errorf("error upserting visual elements: %w", err)
	}
	// Replace examples for this edition's visual elements (by key = edition key in examples)
	if err := csv.ReplaceRowsForKey(s.csvPath(relVisualElementsEx), "key", ed.Key, exRows); err != nil {
		return fmt.Errorf("error upserting visual element examples: %w", err)
	}
	return nil
}

func (s *EditionCSV) DeleteEdition(key string) error {
	if !s.cacheStore.IsWarm() {
		return cacheWarmupError
	}
	locatorKeys, err := s.unreferencedLocatorKeysForEdition(key)
	if err != nil {
		return fmt.Errorf("error collecting locators for edition %s: %w", key, err)
	}

	for _, rel := range []string{
		relItemsManuscript, relItemsPrint, relMDManuscript, relMDPrint,
		relReviews, relShelfmarks, relTranscriptions, relTranslations,
		relCorpuses, relBibliography, relVisualElements,
		relVisualElementsEx, relTitlePage, relFrontispiece,
		relDottedLines, relMentions,
	} {
		if err := csv.DeleteRows(s.csvPath(rel), "key", key); err != nil {
			return fmt.Errorf("error deleting edition from %s: %w", rel, err)
		}
	}
	if err := csv.DeleteRowsFunc(s.csvPath(relConnections), func(r map[string]string) bool {
		return r["key1"] == key || r["key2"] == key
	}); err != nil {
		return fmt.Errorf("error deleting edition from %s: %w", relConnections, err)
	}
	if err := csv.DeleteRowsFunc(s.csvPath(relLocators), func(r map[string]string) bool {
		if r["key"] == key {
			return true
		}
		_, unreferenced := locatorKeys[r["key"]]
		return unreferenced
	}); err != nil {
		return fmt.Errorf("error deleting edition from %s: %w", relLocators, err)
	}
	affectedOtherItems, err := s.deleteEditionClusters(key)
	if err != nil {
		return err
	}
	if err := s.removeEditionFromDiagramDirectories(key); err != nil {
		return fmt.Errorf("error deleting edition from %s: %w", relDiagramDirs, err)
	}
	for _, otherKey := range affectedOtherItems {
		if _, cached := s.cacheStore.Get(otherKey); !cached {
			continue
		}
		if reloaded, err := s.loadEditionByKey(otherKey); err == nil && reloaded != nil {
			s.cacheStore.Set(otherKey, reloaded)
		}
	}
	s.cacheStore.Delete(key)
	if s.onDelete != nil {
		s.onDelete(key)
	}
	return nil
}

// OtherEditionReferencedImageBasenames returns image basenames referenced in
// shelfmarks or visual element examples by editions other than excludeKey.
func (s *EditionCSV) OtherEditionReferencedImageBasenames(excludeKey string) (map[string]struct{}, error) {
	referenced := make(map[string]struct{})
	shRows, err := s.loadCSVRecordsOptional(relShelfmarks)
	if err != nil {
		return nil, err
	}
	for _, r := range shRows {
		if r["key"] == excludeKey {
			continue
		}
		for _, col := range []string{"title_page_img", "frontispiece_img"} {
			if base := futils.SafeBase(r[col]); base != "" && base != ".." {
				referenced[base] = struct{}{}
			}
		}
	}
	exRows, err := s.loadCSVRecordsOptional(relVisualElementsEx)
	if err != nil {
		return nil, err
	}
	for _, r := range exRows {
		if r["key"] == excludeKey {
			continue
		}
		if base := futils.SafeBase(r["path"]); base != "" && base != ".." {
			referenced[base] = struct{}{}
		}
	}
	return referenced, nil
}

func (s *EditionCSV) unreferencedLocatorKeysForEdition(key string) (map[string]struct{}, error) {
	candidateKeys := make(map[string]struct{})
	otherKeys := make(map[string]struct{})
	for _, rel := range []string{relVisualElements, relVisualElementsEx} {
		rows, err := s.loadCSVRecordsOptional(rel)
		if err != nil {
			return nil, err
		}
		for _, r := range rows {
			locKey := strings.TrimSpace(r["locator_key"])
			if locKey == "" {
				continue
			}
			if r["key"] == key {
				candidateKeys[locKey] = struct{}{}
			} else {
				otherKeys[locKey] = struct{}{}
			}
		}
	}
	for k := range otherKeys {
		delete(candidateKeys, k)
	}
	return candidateKeys, nil
}

func (s *EditionCSV) deleteEditionClusters(key string) ([]string, error) {
	ciRows, err := s.loadCSVRecordsOptional(relClusterItems)
	if err != nil {
		return nil, fmt.Errorf("error loading cluster items: %w", err)
	}
	if len(ciRows) == 0 {
		return nil, nil
	}

	affectedClusters := make(map[string]struct{})
	for _, r := range ciRows {
		if r["item_key"] == key && r["cluster_key"] != "" {
			affectedClusters[r["cluster_key"]] = struct{}{}
		}
	}
	if len(affectedClusters) == 0 {
		return nil, nil
	}

	remainingCounts := make(map[string]int, len(affectedClusters))
	seenOther := make(map[string]struct{})
	var affectedOtherItems []string
	for _, r := range ciRows {
		ck := r["cluster_key"]
		if _, ok := affectedClusters[ck]; !ok || r["item_key"] == key {
			continue
		}
		remainingCounts[ck]++
		if itemKey := r["item_key"]; itemKey != "" {
			if _, ok := seenOther[itemKey]; !ok {
				seenOther[itemKey] = struct{}{}
				affectedOtherItems = append(affectedOtherItems, itemKey)
			}
		}
	}

	clustersToDrop := make(map[string]struct{})
	for ck := range affectedClusters {
		if remainingCounts[ck] < 2 {
			clustersToDrop[ck] = struct{}{}
		}
	}

	if err := csv.DeleteRowsFunc(s.csvPath(relClusterItems), func(r map[string]string) bool {
		if r["item_key"] == key {
			return true
		}
		_, drop := clustersToDrop[r["cluster_key"]]
		return drop
	}); err != nil {
		return nil, fmt.Errorf("error deleting edition from cluster items: %w", err)
	}

	if len(clustersToDrop) > 0 {
		if err := csv.DeleteRowsFunc(s.csvPath(relClusters), func(r map[string]string) bool {
			_, drop := clustersToDrop[r["key"]]
			return drop
		}); err != nil {
			return nil, fmt.Errorf("error deleting empty clusters: %w", err)
		}
	}

	return affectedOtherItems, nil
}

func (s *EditionCSV) removeEditionFromDiagramDirectories(key string) error {
	path := s.csvPath(relDiagramDirs)
	data, err := os.ReadFile(path)
	if err != nil {
		if os.IsNotExist(err) {
			return nil
		}
		return err
	}
	var keys []string
	if err := json.Unmarshal(data, &keys); err != nil {
		return err
	}
	kept := make([]string, 0, len(keys))
	for _, k := range keys {
		if diagramcrops.BaseKey(strings.TrimSpace(k)) == key {
			continue
		}
		kept = append(kept, k)
	}
	if len(kept) == len(keys) {
		return nil
	}
	b, err := json.MarshalIndent(kept, "", "  ")
	if err != nil {
		return err
	}
	b = append(b, '\n')
	return os.WriteFile(path, b, 0o644)
}

func (s *EditionCSV) GetEditionByID(key string) (*model.Edition, error) {
	if !s.cacheStore.IsWarm() {
		return nil, cacheWarmupError
	}
	ed, ok := s.cacheStore.Get(key)
	if !ok {
		return nil, nil
	}
	if edTyped, ok := ed.(*model.Edition); ok {
		return edTyped, nil
	}
	return nil, fmt.Errorf("cache contains non-edition value of type %T for key %s", ed, key)
}

// ListEditions returns a page of editions and the total count. Pagination is performed
// in the store: only keys in [offset, offset+limit) are loaded in full; corpus filtering
// uses corpuses.csv only (no full edition load).
func (s *EditionCSV) ListEditions(filter func(e any) bool, orderBy func(e1, e2 any) int, offset, limit int) ([]*model.Edition, int, error) {
	if !s.cacheStore.IsWarm() {
		return nil, 0, cacheWarmupError
	}
	var ob func(k1, k2 string, v1, v2 any) int
	if orderBy != nil {
		ob = func(k1 string, k2 string, v1 any, v2 any) int {
			return orderBy(v1, v2)
		}
	}
	_, editions, total, err := s.cacheStore.GetBulk(filter, ob, offset, limit)
	return lo.Map(editions, func(e any, _ int) *model.Edition {
		if ed, ok := e.(*model.Edition); ok {
			return ed
		}
		log.Printf("ListEditions: cache contains non-edition value of type %T", e)
		return nil
	}), total, err
}

// loadCSVRecordsOptional loads CSV rows from path; if file does not exist returns (nil, nil).
func (s *EditionCSV) loadCSVRecordsOptional(rel string) ([]map[string]string, error) {
	_, rows, err := csv.LoadCSVRecords(s.csvPath(rel))
	if err != nil {
		if os.IsNotExist(err) {
			return nil, nil
		}
		return nil, err
	}
	return rows, nil
}

func findRowByKey(rows []map[string]string, keyField, key string) map[string]string {
	for _, r := range rows {
		if r[keyField] == key {
			return r
		}
	}
	return nil
}

// loadEditionByKey loads one edition by key from CSVs. Returns (nil, nil) if key not found.
func (s *EditionCSV) loadEditionByKey(key string) (*model.Edition, error) {
	_, msRows, _ := csv.LoadCSVRecords(s.csvPath(relItemsManuscript))
	_, printRows, _ := csv.LoadCSVRecords(s.csvPath(relItemsPrint))
	if msRows == nil && printRows == nil {
		return nil, nil
	}
	var itemRow map[string]string
	isManuscript := false
	if itemRow = findRowByKey(msRows, "key", key); itemRow != nil {
		isManuscript = true
	} else if itemRow = findRowByKey(printRows, "key", key); itemRow != nil {
		// print
	} else {
		return nil, nil
	}

	ed := &model.Edition{
		Key:              key,
		ShortTitle:       itemRow["short_title"],
		ShortTitleSource: itemRow["short_title_source"],
		Notes:            itemRow["notes"],
		IsManuscript:     isManuscript,
		HasDiagrams:      formatcov.StrToBoolPtr(itemRow["has_diagrams"]),
	}

	if isManuscript {
		ed.ManuscriptYearFrom = formatcov.IntOpt(itemRow["year_from"])
		ed.ManuscriptYearTo = formatcov.IntOpt(itemRow["year_to"])
		_, mdRows, _ := csv.LoadCSVRecords(s.csvPath(relMDManuscript))
		if md := findRowByKey(mdRows, "key", key); md != nil {
			ed.IsElements = true
			ed.ManuscriptClass = md["class"]
			ed.ManuscriptSubclass = formatcov.StrToPtr(md["subclass"])
			ed.Books = formatcov.CompressedStrToInts(md["elements_books"])
		}
	} else {
		ed.Cities = splitNonEmpty(itemRow["city"])
		ed.Year = formatcov.StrToPtr(itemRow["year"])
		ed.Languages = splitNonEmpty(strings.ToLower(itemRow["language"]))
		ed.Editor = splitNonEmpty(itemRow["author_or_editor"])
		ed.Publisher = splitNonEmpty(itemRow["publisher"])
		ed.Format = formatcov.IntOpt(itemRow["format"])
		ed.Volumes = formatcov.IntOpt(itemRow["volumes"])
		ed.USTCId = formatcov.StrToPtr(itemRow["ustc_id"])
		_, trRows, _ := csv.LoadCSVRecords(s.csvPath(relTranscriptions))
		if tr := findRowByKey(trRows, "key", key); tr != nil {
			ed.Title = formatcov.StrToPtr(tr["title"])
			ed.Imprint = formatcov.StrToPtr(tr["imprint"])
			ed.Colophon = formatcov.StrToPtr(tr["colophon"])
			ed.Frontispiece = formatcov.StrToPtr(tr["frontispiece"])
		}
		_, mdRows, _ := csv.LoadCSVRecords(s.csvPath(relMDPrint))
		if md := findRowByKey(mdRows, "key", key); md != nil {
			ed.IsElements = true
			ed.Books = formatcov.CompressedStrToInts(md["elements_books"])
			ed.AdditionalContent = splitNonEmpty(md["additional_content"])
			ed.WardhaughClassification = md["wardhaugh_classification"]
		}
		_, tlRows, _ := csv.LoadCSVRecords(s.csvPath(relTranslations))
		for _, r := range tlRows {
			if r["key"] != key {
				continue
			}
			switch r["field"] {
			case "title":
				ed.TitleEN = formatcov.StrToPtr(r["en"])
			case "imprint":
				ed.ImprintEN = formatcov.StrToPtr(r["en"])
			case "colophon":
				ed.ColophonEN = formatcov.StrToPtr(r["en"])
			case "frontispiece":
				ed.FrontispieceEN = formatcov.StrToPtr(r["en"])
			}
		}
	}

	_, shRows, _ := csv.LoadCSVRecords(s.csvPath(relShelfmarks))
	for _, r := range shRows {
		if r["key"] != key {
			continue
		}
		ed.Shelfmarks = append(ed.Shelfmarks, *shelfmarkFromCSVRow(r))
	}

	_, corpRows, _ := csv.LoadCSVRecords(s.csvPath(relCorpuses))
	if cr := findRowByKey(corpRows, "key", key); cr != nil && cr["study"] != "" {
		ed.Corpus = splitNonEmpty(cr["study"])
	}

	_, bibRows, _ := csv.LoadCSVRecords(s.csvPath(relBibliography))
	for _, r := range bibRows {
		if r["key"] == key && r["citation"] != "" {
			ed.Bibliography = append(ed.Bibliography, r["citation"])
		}
	}

	_, revRows, _ := csv.LoadCSVRecords(s.csvPath(relReviews))
	ed.Verified = findRowByKey(revRows, "key", key) != nil

	_, ciRows, _ := csv.LoadCSVRecords(s.csvPath(relClusterItems))
	for _, r := range ciRows {
		if r["item_key"] == key && r["cluster_key"] != "" {
			// find parent in same cluster
			for _, r2 := range ciRows {
				if r2["cluster_key"] == r["cluster_key"] && r2["item_key"] != key {
					ed.ReprintOf = formatcov.StrToPtr(r2["item_key"])
					break
				}
			}
			break
		}
	}

	_, locRows, _ := csv.LoadCSVRecords(s.csvPath(relLocators))
	locByKey := make(map[string]*model.EditionLocator)
	for _, r := range locRows {
		loc := rowToLocator(r)
		if loc != nil {
			locByKey[loc.Key] = loc
		}
	}
	_, veRows, _ := csv.LoadCSVRecords(s.csvPath(relVisualElements))
	_, exRows, _ := csv.LoadCSVRecords(s.csvPath(relVisualElementsEx))
	for _, r := range veRows {
		if r["key"] != key {
			continue
		}
		ve := model.EditionVisualElement{
			VisualElementType: r["visual_element_type"],
			LocatorType:       r["locator_type"],
			Notes:             r["notes"],
		}
		if locKey := r["locator_key"]; locKey != "" {
			ve.Locator = locByKey[locKey]
		}
		for _, ex := range exRows {
			if ex["key"] != key {
				continue
			}
			exLocKey := ex["locator_key"]
			if ve.Locator != nil && exLocKey != ve.Locator.Key {
				continue
			}
			if ve.Locator == nil && exLocKey != "" {
				continue
			}
			exItem := model.EditionVisualExample{Img: ex["path"]}
			if exLocKey != "" {
				exItem.Locator = locByKey[exLocKey]
				exItem.HasLocator = true
			}
			ve.Examples = append(ve.Examples, exItem)
		}
		ed.VisualElements = append(ed.VisualElements, ve)
	}

	diagramKeys, _ := s.loadDiagramDirectoryKeys()
	if diagramKeys != nil {
		_, ed.DiagramCropsAvailable = diagramKeys[key]
	}
	ed.VisualElementsTypes = uniqueNonEmptyVisualElementTypes(ed.VisualElements)
	ed.TitlePageStatus = s.calcTitlePageStatus(ed)

	return ed, nil
}

func (s *EditionCSV) collectEditionKeys() ([]string, error) {
	seen := make(map[string]struct{})
	var keys []string
	for _, rel := range []string{relItemsManuscript, relItemsPrint} {
		_, rows, err := csv.LoadCSVRecords(s.csvPath(rel))
		if err != nil {
			return nil, err
		}
		for _, r := range rows {
			k := r["key"]
			if k != "" {
				if _, ok := seen[k]; !ok {
					seen[k] = struct{}{}
					keys = append(keys, k)
				}
			}
		}
	}
	return keys, nil
}

// preloadedEditionRows holds all CSV data in memory for one bulk load.
type preloadedEditionRows struct {
	msRows         []map[string]string
	printRows      []map[string]string
	mdManuscript   []map[string]string
	mdPrint        []map[string]string
	transcriptions []map[string]string
	translations   []map[string]string
	shelfmarks     []map[string]string
	corpuses       []map[string]string
	bibliography   []map[string]string
	reviews        []map[string]string
	clusterItems   []map[string]string
	locators       []map[string]string
	veRows         []map[string]string
	exRows         []map[string]string
	diagramDirKeys map[string]struct{}
}

// loadAllCSVsOnce reads each edition CSV once. Missing files yield nil slices.
func (s *EditionCSV) loadAllCSVsOnce() (*preloadedEditionRows, error) {
	p := &preloadedEditionRows{}
	_, p.msRows, _ = csv.LoadCSVRecords(s.csvPath(relItemsManuscript))
	_, p.printRows, _ = csv.LoadCSVRecords(s.csvPath(relItemsPrint))
	if p.msRows == nil && p.printRows == nil {
		return p, nil
	}
	_, p.mdManuscript, _ = csv.LoadCSVRecords(s.csvPath(relMDManuscript))
	_, p.mdPrint, _ = csv.LoadCSVRecords(s.csvPath(relMDPrint))
	_, p.transcriptions, _ = csv.LoadCSVRecords(s.csvPath(relTranscriptions))
	_, p.translations, _ = csv.LoadCSVRecords(s.csvPath(relTranslations))
	_, p.shelfmarks, _ = csv.LoadCSVRecords(s.csvPath(relShelfmarks))
	_, p.corpuses, _ = csv.LoadCSVRecords(s.csvPath(relCorpuses))
	_, p.bibliography, _ = csv.LoadCSVRecords(s.csvPath(relBibliography))
	_, p.reviews, _ = csv.LoadCSVRecords(s.csvPath(relReviews))
	_, p.clusterItems, _ = csv.LoadCSVRecords(s.csvPath(relClusterItems))
	_, p.locators, _ = csv.LoadCSVRecords(s.csvPath(relLocators))
	_, p.veRows, _ = csv.LoadCSVRecords(s.csvPath(relVisualElements))
	_, p.exRows, _ = csv.LoadCSVRecords(s.csvPath(relVisualElementsEx))
	p.diagramDirKeys, _ = s.loadDiagramDirectoryKeys()
	return p, nil
}

// loadDiagramDirectoryKeys reads diagram-directories.json and returns a set of edition keys.
func (s *EditionCSV) loadDiagramDirectoryKeys() (map[string]struct{}, error) {
	return LoadDiagramDirectoryKeys(s.itemsMetadataDir)
}

// LoadDiagramDirectoryKeys reads diagram-directories.json and returns a set of edition keys.
func LoadDiagramDirectoryKeys(itemsMetadataDir string) (map[string]struct{}, error) {
	path := filepath.Join(itemsMetadataDir, relDiagramDirs)
	data, err := os.ReadFile(path)
	if err != nil {
		if os.IsNotExist(err) {
			return nil, nil
		}
		return nil, err
	}
	var keys []string
	if err := json.Unmarshal(data, &keys); err != nil {
		return nil, err
	}
	out := make(map[string]struct{}, len(keys))
	for _, k := range keys {
		k = strings.TrimSpace(k)
		if k != "" {
			out[k] = struct{}{}
		}
	}
	return out, nil
}

// LoadAllEditions reads each CSV once and builds all editions in memory. Use for cache warming.
func (s *EditionCSV) LoadAllEditions() (map[string]*model.Edition, error) {
	var out = make(map[string]*model.Edition)
	keys, err := s.collectEditionKeys()
	if err != nil {
		return nil, err
	}
	if len(keys) == 0 {
		return out, nil
	}
	preloaded, err := s.loadAllCSVsOnce()
	if err != nil {
		return nil, err
	}
	if preloaded.msRows == nil && preloaded.printRows == nil {
		return out, nil
	}
	for _, key := range keys {
		ed := s.buildEditionFromPreloaded(key, preloaded)
		if ed != nil {
			out[key] = ed
		}
	}
	return out, nil
}

// buildEditionFromPreloaded constructs one edition from preloaded CSV rows. Returns nil if key not found.
func (s *EditionCSV) buildEditionFromPreloaded(key string, p *preloadedEditionRows) *model.Edition {
	var itemRow map[string]string
	isManuscript := false
	if itemRow = findRowByKey(p.msRows, "key", key); itemRow != nil {
		isManuscript = true
	} else if itemRow = findRowByKey(p.printRows, "key", key); itemRow != nil {
	} else {
		return nil
	}
	ed := &model.Edition{
		Key:              key,
		ShortTitle:       itemRow["short_title"],
		ShortTitleSource: itemRow["short_title_source"],
		Notes:            itemRow["notes"],
		IsManuscript:     isManuscript,
		HasDiagrams:      formatcov.StrToBoolPtr(itemRow["has_diagrams"]),
	}
	if isManuscript {
		ed.ManuscriptYearFrom = formatcov.IntOpt(itemRow["year_from"])
		ed.ManuscriptYearTo = formatcov.IntOpt(itemRow["year_to"])
		if md := findRowByKey(p.mdManuscript, "key", key); md != nil {
			ed.IsElements = true
			ed.ManuscriptClass = md["class"]
			ed.ManuscriptSubclass = formatcov.StrToPtr(md["subclass"])
			ed.Books = formatcov.CompressedStrToInts(md["elements_books"])
		}
	} else {
		ed.Cities = splitNonEmpty(itemRow["city"])
		ed.Year = formatcov.StrToPtr(itemRow["year"])
		ed.Languages = splitNonEmpty(strings.ToLower(itemRow["language"]))
		ed.Editor = splitNonEmpty(itemRow["author_or_editor"])
		ed.Publisher = splitNonEmpty(itemRow["publisher"])
		ed.Format = formatcov.IntOpt(itemRow["format"])
		ed.Volumes = formatcov.IntOpt(itemRow["volumes"])
		ed.USTCId = formatcov.StrToPtr(itemRow["ustc_id"])
		if tr := findRowByKey(p.transcriptions, "key", key); tr != nil {
			ed.Title = formatcov.StrToPtr(tr["title"])
			ed.Imprint = formatcov.StrToPtr(tr["imprint"])
			ed.Colophon = formatcov.StrToPtr(tr["colophon"])
			ed.Frontispiece = formatcov.StrToPtr(tr["frontispiece"])
		}
		if md := findRowByKey(p.mdPrint, "key", key); md != nil {
			ed.IsElements = true
			ed.Books = formatcov.CompressedStrToInts(md["elements_books"])
			ed.AdditionalContent = splitNonEmpty(md["additional_content"])
			ed.WardhaughClassification = md["wardhaugh_classification"]
		}
		for _, r := range p.translations {
			if r["key"] != key {
				continue
			}
			switch r["field"] {
			case "title":
				ed.TitleEN = formatcov.StrToPtr(r["en"])
			case "imprint":
				ed.ImprintEN = formatcov.StrToPtr(r["en"])
			case "colophon":
				ed.ColophonEN = formatcov.StrToPtr(r["en"])
			case "frontispiece":
				ed.FrontispieceEN = formatcov.StrToPtr(r["en"])
			}
		}
	}
	for _, r := range p.shelfmarks {
		if r["key"] != key {
			continue
		}
		ed.Shelfmarks = append(ed.Shelfmarks, *shelfmarkFromCSVRow(r))
	}
	if cr := findRowByKey(p.corpuses, "key", key); cr != nil && cr["study"] != "" {
		ed.Corpus = splitNonEmpty(cr["study"])
	}
	for _, r := range p.bibliography {
		if r["key"] == key && r["citation"] != "" {
			ed.Bibliography = append(ed.Bibliography, r["citation"])
		}
	}
	ed.Verified = findRowByKey(p.reviews, "key", key) != nil
	for _, r := range p.clusterItems {
		if r["item_key"] == key && r["cluster_key"] != "" {
			for _, r2 := range p.clusterItems {
				if r2["cluster_key"] == r["cluster_key"] && r2["item_key"] != key {
					ed.ReprintOf = formatcov.StrToPtr(r2["item_key"])
					break
				}
			}
			break
		}
	}
	locByKey := make(map[string]*model.EditionLocator)
	for _, r := range p.locators {
		loc := rowToLocator(r)
		if loc != nil {
			locByKey[loc.Key] = loc
		}
	}
	for _, r := range p.veRows {
		if r["key"] != key {
			continue
		}
		ve := model.EditionVisualElement{
			VisualElementType: r["visual_element_type"],
			LocatorType:       r["locator_type"],
			Notes:             r["notes"],
		}
		if locKey := r["locator_key"]; locKey != "" {
			ve.Locator = locByKey[locKey]
		}
		for _, ex := range p.exRows {
			if ex["key"] != key {
				continue
			}
			exLocKey := ex["locator_key"]
			if ve.Locator != nil && exLocKey != ve.Locator.Key {
				continue
			}
			if ve.Locator == nil && exLocKey != "" {
				continue
			}
			exItem := model.EditionVisualExample{Img: ex["path"]}
			if exLocKey != "" {
				exItem.Locator = locByKey[exLocKey]
				exItem.HasLocator = true
			}
			ve.Examples = append(ve.Examples, exItem)
		}
		ed.VisualElements = append(ed.VisualElements, ve)
	}
	if p.diagramDirKeys != nil {
		_, ed.DiagramCropsAvailable = p.diagramDirKeys[key]
	}
	ed.VisualElementsTypes = uniqueNonEmptyVisualElementTypes(ed.VisualElements)
	ed.TitlePageStatus = s.calcTitlePageStatus(ed)
	return ed
}

func (s *EditionCSV) calcTitlePageStatus(ed *model.Edition) model.EditionTitlePageStatus {
	hasTitle := ed.Title != nil && *ed.Title != ""
	hasTitleImage := false
	for _, sh := range ed.Shelfmarks {
		if sh.TitlePageImg != "" {
			hasTitleImage = true
			break
		}
	}
	if hasTitleImage {
		if hasTitle {
			return model.EditionTitlePageStatusYesBasedOnDigitalFacsimile
		}

		return model.EditionTitlePageStatusNo
	}

	if hasTitle {
		return model.EditionTitlePageStatusYesBasedOnCatalogLongTitle
	}

	return model.EditionTitlePageStatusUnknown
}

func splitNonEmpty(s string) []string {
	if s == "" {
		return nil
	}
	var out []string
	for _, p := range strings.Split(s, ",") {
		if t := strings.TrimSpace(p); t != "" {
			out = append(out, t)
		}
	}
	return out
}

func uniqueNonEmptyVisualElementTypes(visualElements []model.EditionVisualElement) []string {
	if len(visualElements) == 0 {
		return nil
	}
	seen := make(map[string]struct{}, len(visualElements))
	var out []string
	for _, ve := range visualElements {
		if ve.VisualElementType == "" {
			continue
		}
		if _, ok := seen[ve.VisualElementType]; ok {
			continue
		}
		seen[ve.VisualElementType] = struct{}{}
		out = append(out, ve.VisualElementType)
	}
	return out
}

func rowToLocator(r map[string]string) *model.EditionLocator {
	if r["key"] == "" {
		return nil
	}
	return &model.EditionLocator{
		Key:             r["key"],
		Value:           r["value"],
		PageType:        r["page_type"],
		PageValue:       formatcov.StrToPtr(r["page_value"]),
		Type:            formatcov.StrToPtr(r["type"]),
		FirstOrderType:  formatcov.StrToPtr(r["first_order_type"]),
		FirstOrderValue: formatcov.StrToPtr(r["first_order_value"]),
	}
}

func locatorRow(l *model.EditionLocator) map[string]string {
	if l == nil {
		return nil
	}
	m := map[string]string{
		"key":               l.Key,
		"value":             l.Value,
		"page_type":         l.PageType,
		"page_value":        formatcov.PtrToStr(l.PageValue),
		"type":              formatcov.PtrToStr(l.Type),
		"first_order_type":  formatcov.PtrToStr(l.FirstOrderType),
		"first_order_value": formatcov.PtrToStr(l.FirstOrderValue),
	}
	return m
}
