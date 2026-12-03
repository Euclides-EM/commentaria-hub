package store

import (
	"fmt"
	"os"
	"path/filepath"
	"strings"

	"github.com/Euclides-EM/commentaria-hub/ocrflow/pkg/csv"
)

const (
	relTitlePage       = "title_page.csv"
	relFrontispiece    = "frontispiece.csv"
	relDottedLines     = "dotted_lines.csv"
	relMentions        = "mentions.csv"
	relConnections     = "connections.csv"
	relSelectedStudies = "items_print_elements_or_selected_studies.csv"
	imageVariantsDir   = "_variants"
)

var editionKeyedCSVs = []string{
	relItemsManuscript, relItemsPrint, relMDManuscript, relMDPrint,
	relReviews, relShelfmarks, relTranscriptions, relTranslations,
	relCorpuses, relBibliography, relVisualElements, relVisualElementsEx,
	relTitlePage, relFrontispiece, relDottedLines, relMentions, relSelectedStudies,
}

var editionImageMarkers = []string{"_tp", "_frontispiece", "_front", "_facsimile"}

func csvCell(row map[string]string, field string) string {
	if v, ok := row[field]; ok {
		return v
	}
	return row["\ufeff"+field]
}

func (s *EditionCSV) removeEditionData(key string) error {
	if err := s.removeEditionImages(key); err != nil {
		return err
	}
	for _, rel := range editionKeyedCSVs {
		if err := s.removeRows(rel, func(r map[string]string) bool {
			return csvCell(r, "key") == key
		}); err != nil {
			return err
		}
	}
	if err := s.removeRows(relConnections, func(r map[string]string) bool {
		return csvCell(r, "key1") == key || csvCell(r, "key2") == key
	}); err != nil {
		return err
	}
	if err := s.removeRows(relClusterItems, func(r map[string]string) bool {
		return csvCell(r, "item_key") == key
	}); err != nil {
		return err
	}
	usedClusters, err := s.collectValues(relClusterItems, "cluster_key")
	if err != nil {
		return err
	}
	if err := s.removeRows(relClusters, func(r map[string]string) bool {
		return !isKeyIn(usedClusters, csvCell(r, "key"))
	}); err != nil {
		return err
	}
	usedLocators := make(map[string]struct{})
	for _, rel := range []string{relVisualElements, relVisualElementsEx} {
		used, err := s.collectValues(rel, "locator_key")
		if err != nil {
			return err
		}
		for k := range used {
			usedLocators[k] = struct{}{}
		}
	}
	return s.removeRows(relLocators, func(r map[string]string) bool {
		return !isKeyIn(usedLocators, csvCell(r, "key"))
	})
}

func (s *EditionCSV) removeRows(rel string, drop func(map[string]string) bool) error {
	header, rows, err := csv.LoadCSVRecords(s.csvPath(rel))
	if err != nil {
		if os.IsNotExist(err) {
			return nil
		}
		return fmt.Errorf("error loading %s: %w", rel, err)
	}
	kept := make([]map[string]string, 0, len(rows))
	for _, r := range rows {
		if !drop(r) {
			kept = append(kept, r)
		}
	}
	if len(kept) == len(rows) {
		return nil
	}
	if err := csv.SaveCSVRecords(s.csvPath(rel), header, kept); err != nil {
		return fmt.Errorf("error saving %s: %w", rel, err)
	}
	return nil
}

func (s *EditionCSV) collectValues(rel, field string) (map[string]struct{}, error) {
	rows, err := s.loadCSVRecordsOptional(rel)
	if err != nil {
		return nil, fmt.Errorf("error loading %s: %w", rel, err)
	}
	out := make(map[string]struct{})
	for _, r := range rows {
		if v := csvCell(r, field); v != "" {
			out[v] = struct{}{}
		}
	}
	return out, nil
}

func (s *EditionCSV) removeEditionImages(key string) error {
	if s.imagesDir == "" {
		return nil
	}
	entries, err := os.ReadDir(s.imagesDir)
	if err != nil {
		if os.IsNotExist(err) {
			return nil
		}
		return fmt.Errorf("error listing images in %s: %w", s.imagesDir, err)
	}
	referenced := make(map[string]struct{})
	candidates := make(map[string]struct{})
	addImages := func(rel string, fields ...string) error {
		rows, err := s.loadCSVRecordsOptional(rel)
		if err != nil {
			return fmt.Errorf("error loading %s: %w", rel, err)
		}
		for _, r := range rows {
			target := referenced
			if csvCell(r, "key") == key {
				target = candidates
			}
			for _, f := range fields {
				if v := strings.TrimSpace(csvCell(r, f)); v != "" {
					target[filepath.Base(v)] = struct{}{}
				}
			}
		}
		return nil
	}
	if err := addImages(relShelfmarks, "title_page_img", "frontispiece_img"); err != nil {
		return err
	}
	if err := addImages(relVisualElementsEx, "path"); err != nil {
		return err
	}
	for _, entry := range entries {
		name := entry.Name()
		if entry.IsDir() || isKeyIn(referenced, name) {
			continue
		}
		imageKey, ok := editionKeyFromImageName(name)
		if !isKeyIn(candidates, name) && !(ok && strings.EqualFold(imageKey, key)) {
			continue
		}
		if err := os.Remove(filepath.Join(s.imagesDir, name)); err != nil {
			return fmt.Errorf("error deleting image %s: %w", name, err)
		}
		if err := s.removeImageVariants(name); err != nil {
			return err
		}
	}
	return nil
}

func (s *EditionCSV) removeImageVariants(name string) error {
	variantDirs, err := os.ReadDir(filepath.Join(s.imagesDir, imageVariantsDir))
	if err != nil {
		if os.IsNotExist(err) {
			return nil
		}
		return fmt.Errorf("error listing image variants: %w", err)
	}
	base := strings.TrimSuffix(name, filepath.Ext(name)) + ".jpg"
	for _, dir := range variantDirs {
		if !dir.IsDir() {
			continue
		}
		p := filepath.Join(s.imagesDir, imageVariantsDir, dir.Name(), base)
		if err := os.Remove(p); err != nil && !os.IsNotExist(err) {
			return fmt.Errorf("error deleting image variant %s: %w", p, err)
		}
	}
	return nil
}

func editionKeyFromImageName(filename string) (string, bool) {
	name := strings.TrimSuffix(filename, filepath.Ext(filename))
	for _, marker := range editionImageMarkers {
		if strings.HasSuffix(name, marker) {
			return strings.TrimSuffix(name, marker), true
		}
		if idx := strings.Index(name, marker+"_"); idx > 0 {
			return name[:idx], true
		}
	}
	return "", false
}

func isKeyIn(set map[string]struct{}, key string) bool {
	_, ok := set[key]
	return ok
}
