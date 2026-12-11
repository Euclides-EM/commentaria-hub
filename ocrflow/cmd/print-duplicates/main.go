// Command print-duplicates reports possible duplicate print editions for review.
package main

import (
	"encoding/csv"
	"flag"
	"fmt"
	"io"
	"os"
	"sort"
	"strings"
	"unicode"
)

type record struct {
	key    string
	fields map[string]string
	grams  map[string]map[string]int
}
type match struct {
	a, b               int
	reasons, conflicts []string
	certainty          string
}

func normalize(s string) string { return strings.Join(strings.Fields(strings.ToLower(s)), " ") }
func present(s string) bool     { return s != "" && s != "-" && s != "?" }
func grams(s string) map[string]int {
	r := []rune(normalize(s))
	m := map[string]int{}
	for i := 0; i+1 < len(r); i++ {
		m[string(r[i:i+2])]++
	}
	return m
}
func similarity(a, b map[string]int) float64 {
	if len(a) == 0 || len(b) == 0 {
		return 0
	}
	n, m, common := 0, 0, 0
	for _, v := range a {
		n += v
	}
	for _, v := range b {
		m += v
	}
	if n > 2*m || m > 2*n {
		return 0
	}
	if len(a) > len(b) {
		a, b = b, a
	}
	for k, v := range a {
		w := b[k]
		if w < v {
			common += w
		} else {
			common += v
		}
	}
	return float64(2*common) / float64(n+m)
}
func textMatch(a, b record, field string, threshold float64) (bool, string) {
	x, y := a.fields[field], b.fields[field]
	if !present(x) || !present(y) {
		return false, ""
	}
	if x == y {
		return true, "exact"
	}
	score := similarity(a.grams[field], b.grams[field])
	if score >= threshold {
		return true, fmt.Sprintf("similar %.1f%%", score*100)
	}
	return false, ""
}
func id(s string) string {
	return strings.TrimFunc(s, func(r rune) bool { return unicode.IsSpace(r) })
}
func compare(a, b record) (match, bool) {
	m := match{}
	sameID := present(a.fields["ustc_id"]) && present(b.fields["ustc_id"]) && id(a.fields["ustc_id"]) == id(b.fields["ustc_id"])
	if sameID {
		m.reasons = append(m.reasons, "USTC ID matches: "+a.fields["ustc_id"])
	} else if present(a.fields["ustc_id"]) && present(b.fields["ustc_id"]) {
		m.conflicts = append(m.conflicts, fmt.Sprintf("different USTC IDs (%s / %s)", a.fields["ustc_id"], b.fields["ustc_id"]))
	}
	year := present(a.fields["year"]) && a.fields["year"] == b.fields["year"]
	if present(a.fields["year"]) && present(b.fields["year"]) && !year {
		m.conflicts = append(m.conflicts, fmt.Sprintf("different years (%s / %s)", a.fields["year"], b.fields["year"]))
	}
	author, at := textMatch(a, b, "author_or_editor", 0.80)
	city, ct := textMatch(a, b, "city", 0.85)
	if present(a.fields["city"]) && present(b.fields["city"]) && !city {
		m.conflicts = append(m.conflicts, fmt.Sprintf("different cities (%s / %s)", a.fields["city"], b.fields["city"]))
	}
	if author {
		m.reasons = append(m.reasons, "author/editor matches ("+at+")")
	}
	if city {
		m.reasons = append(m.reasons, "city matches ("+ct+")")
	}
	if year {
		m.reasons = append(m.reasons, "year matches: "+a.fields["year"])
	}
	title, tt := textMatch(a, b, "short_title", 0.88)
	compatibleTitle, _ := textMatch(a, b, "short_title", 0.65)
	if present(a.fields["short_title"]) && present(b.fields["short_title"]) && !compatibleTitle {
		m.conflicts = append(m.conflicts, "short titles differ; check for different works or incorrect metadata")
	}
	page, pt := textMatch(a, b, "title", 0.90)
	compatiblePage, _ := textMatch(a, b, "title", 0.65)
	if present(a.fields["title"]) && present(b.fields["title"]) && !compatiblePage {
		m.conflicts = append(m.conflicts, "title-page transcriptions differ; check for different works or incomplete text")
	}
	imprint, it := textMatch(a, b, "imprint", 0.90)
	if title {
		m.reasons = append(m.reasons, "short title matches ("+tt+")")
	}
	if page {
		m.reasons = append(m.reasons, "title-page transcription matches ("+pt+")")
	}
	if imprint {
		m.reasons = append(m.reasons, "imprint transcription matches ("+it+")")
	}
	publisher, pubt := textMatch(a, b, "publisher", 0.85)
	if publisher {
		m.reasons = append(m.reasons, "publisher matches ("+pubt+")")
	}
	if !(sameID || (author && city && year) || page || (year && (title || imprint) && (author || city || publisher))) {
		return m, false
	}
	m.certainty = "medium"
	if sameID || (page && (year || imprint)) {
		m.certainty = "high"
	}
	if len(m.conflicts) > 0 || (!sameID && !title && !page && !imprint) {
		m.certainty = "low"
	}
	return m, true
}
func readCSV(path string) ([]map[string]string, error) {
	f, e := os.Open(path)
	if e != nil {
		return nil, e
	}
	defer f.Close()
	r := csv.NewReader(f)
	headers, e := r.Read()
	if e != nil {
		return nil, e
	}
	var rows []map[string]string
	for {
		row, e := r.Read()
		if e == io.EOF {
			break
		}
		if e != nil {
			return nil, fmt.Errorf("%s: %w", path, e)
		}
		v := map[string]string{}
		for i, h := range headers {
			v[h] = row[i]
		}
		rows = append(rows, v)
	}
	return rows, nil
}
func load(prints, paratext string) ([]record, error) {
	rows, e := readCSV(prints)
	if e != nil {
		return nil, e
	}
	pages, e := readCSV(paratext)
	if e != nil {
		return nil, e
	}
	byKey := map[string]map[string]string{}
	for _, p := range pages {
		if _, ok := byKey[p["key"]]; ok {
			return nil, fmt.Errorf("duplicate paratext key %q", p["key"])
		}
		byKey[p["key"]] = p
	}
	seen := map[string]bool{}
	var out []record
	for _, r := range rows {
		key := r["key"]
		if key == "" || seen[key] {
			return nil, fmt.Errorf("empty or duplicate print key %q", key)
		}
		seen[key] = true
		for _, f := range []string{"title", "imprint"} {
			r[f] = byKey[key][f]
		}
		for k, v := range r {
			r[k] = normalize(v)
		}
		rec := record{key: key, fields: r, grams: map[string]map[string]int{}}
		for _, f := range []string{"author_or_editor", "city", "short_title", "title", "imprint", "publisher"} {
			rec.grams[f] = grams(r[f])
		}
		out = append(out, rec)
	}
	sort.Slice(out, func(i, j int) bool { return out[i].key < out[j].key })
	return out, nil
}
func report(w io.Writer, records []record) {
	parent := make([]int, len(records))
	for i := range parent {
		parent[i] = i
	}
	var root func(int) int
	root = func(i int) int {
		if parent[i] != i {
			parent[i] = root(parent[i])
		}
		return parent[i]
	}
	var matches []match
	for i := range records {
		for j := i + 1; j < len(records); j++ {
			m, ok := compare(records[i], records[j])
			if ok {
				m.a = i
				m.b = j
				matches = append(matches, m)
				parent[root(j)] = root(i)
			}
		}
	}
	groups := map[int][]match{}
	for _, m := range matches {
		k := root(m.a)
		groups[k] = append(groups[k], m)
	}
	keys := make([]int, 0, len(groups))
	for k := range groups {
		keys = append(keys, k)
	}
	sort.Slice(keys, func(i, j int) bool { return records[keys[i]].key < records[keys[j]].key })
	fmt.Fprintf(w, "# Suspected duplicate print records\n\n%d records checked; %d clusters and %d matching pairs found. These are candidates for human review, not confirmed duplicates. Clusters are connected components: not every pair in a cluster necessarily matches. Certainty is heuristic; conflicts and matches based only on author, city and year are low certainty.\n\n", len(records), len(groups), len(matches))
	for n, k := range keys {
		ms := groups[k]
		members := map[int]bool{}
		for _, m := range ms {
			members[m.a] = true
			members[m.b] = true
		}
		ids := make([]string, 0, len(members))
		for i := range members {
			ids = append(ids, records[i].key)
		}
		sort.Strings(ids)
		for i := range ids {
			ids[i] = "`" + strings.ReplaceAll(ids[i], "`", "\\`") + "`"
		}
		fmt.Fprintf(w, "## Cluster %d: %s\n\n", n+1, strings.Join(ids, ", "))
		for _, m := range ms {
			fmt.Fprintf(w, "- **%s ↔ %s — %s certainty:** %s", records[m.a].key, records[m.b].key, m.certainty, strings.Join(m.reasons, "; "))
			if len(m.conflicts) > 0 {
				fmt.Fprintf(w, ". Conflicts: %s", strings.Join(m.conflicts, "; "))
			}
			fmt.Fprintln(w, ".")
		}
		fmt.Fprintln(w)
	}
}
func main() {
	prints := flag.String("prints", "store/items_metadata/items_print.csv", "print records CSV")
	pages := flag.String("paratext", "store/items_metadata/paratext_transcriptions.csv", "paratext transcriptions CSV")
	output := flag.String("out", "print-duplicates.md", "output Markdown report")
	flag.Parse()
	if flag.NArg() != 0 {
		fmt.Fprintln(os.Stderr, "unexpected positional arguments")
		os.Exit(2)
	}
	records, e := load(*prints, *pages)
	if e != nil {
		fmt.Fprintln(os.Stderr, e)
		os.Exit(1)
	}
	f, e := os.Create(*output)
	if e != nil {
		fmt.Fprintln(os.Stderr, e)
		os.Exit(1)
	}
	report(f, records)
	if e = f.Close(); e != nil {
		fmt.Fprintln(os.Stderr, e)
		os.Exit(1)
	}
	fmt.Printf("Wrote %s\n", *output)
}
