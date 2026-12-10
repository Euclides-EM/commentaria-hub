package main

import (
	"bytes"
	"strings"
	"testing"
)

func rec(key string, fields map[string]string) record {
	for k, v := range fields {
		fields[k] = normalize(v)
	}
	r := record{key: key, fields: fields, grams: map[string]map[string]int{}}
	for _, f := range []string{"author_or_editor", "city", "short_title", "title", "imprint", "publisher"} {
		r.grams[f] = grams(fields[f])
	}
	return r
}
func TestCompareEvidence(t *testing.T) {
	tests := []struct {
		name      string
		a, b      map[string]string
		want      bool
		certainty string
	}{
		{"identifier", map[string]string{"ustc_id": "123"}, map[string]string{"ustc_id": "123"}, true, "high"},
		{"placeholder", map[string]string{"ustc_id": "-"}, map[string]string{"ustc_id": "-"}, false, ""},
		{"main fields fuzzy", map[string]string{"author_or_editor": "John Smithson", "city": "London", "year": "1600"}, map[string]string{"author_or_editor": "John Smythson", "city": "LONDON", "year": "1600"}, true, "low"},
		{"title page whitespace", map[string]string{"title": "THE ELEMENTS\n of geometry"}, map[string]string{"title": "the elements  OF geometry"}, true, "medium"},
		{"conflict", map[string]string{"ustc_id": "123", "year": "1600"}, map[string]string{"ustc_id": "123", "year": "1601"}, true, "low"},
		{"common year", map[string]string{"year": "1600"}, map[string]string{"year": "1600"}, false, ""},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			m, ok := compare(rec("a", tt.a), rec("b", tt.b))
			if ok != tt.want || (ok && m.certainty != tt.certainty) {
				t.Fatalf("got %v %#v", ok, m)
			}
		})
	}
}
func TestReportClustersExplainEdges(t *testing.T) {
	rs := []record{rec("a", map[string]string{"ustc_id": "1"}), rec("b", map[string]string{"ustc_id": "1", "year": "1600", "city": "Paris", "author_or_editor": "Smith"}), rec("c", map[string]string{"year": "1600", "city": "Paris", "author_or_editor": "Smith"})}
	var b bytes.Buffer
	report(&b, rs)
	s := b.String()
	for _, want := range []string{"1 clusters and 2 matching pairs", "`a`, `b`, `c`", "a ↔ b", "b ↔ c", "USTC ID matches", "author/editor matches"} {
		if !strings.Contains(s, want) {
			t.Errorf("missing %q in %s", want, s)
		}
	}
}

func TestCityConflictDowngradesSameIdentifier(t *testing.T) {
	a := rec("a", map[string]string{"ustc_id": "123", "city": "Amsterdam"})
	b := rec("b", map[string]string{"ustc_id": "123", "city": "Franeker"})
	m, ok := compare(a, b)
	if !ok || m.certainty != "low" || !strings.Contains(strings.Join(m.conflicts, " "), "amsterdam / franeker") {
		t.Fatalf("missing city conflict: %+v", m)
	}
}

func TestDifferentTitlePagesFlagSharedMetadata(t *testing.T) {
	a := rec("a", map[string]string{"author_or_editor": "Henrion", "city": "Paris", "year": "1620", "title": "Cosmographie ou traitte general des choses celestes"})
	b := rec("b", map[string]string{"author_or_editor": "Henrion", "city": "Paris", "year": "1620", "title": "Briefve explication de l'usage de l'astrolabe"})
	m, ok := compare(a, b)
	if !ok || m.certainty != "low" || !strings.Contains(strings.Join(m.conflicts, " "), "title-page transcriptions differ") {
		t.Fatalf("missing title conflict: %+v", m)
	}
}
