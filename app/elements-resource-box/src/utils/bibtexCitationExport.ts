import type { Item } from "../types";

// BibTeX values are braced to preserve the capitalization of historical titles.
function escapeValue(value: string): string {
  const escapes: Record<string, string> = {
    "\\": "\\textbackslash{}",
    "{": "\\{",
    "}": "\\}",
    "&": "\\&",
    "%": "\\%",
    $: "\\$",
    "#": "\\#",
    _: "\\_",
    "~": "\\textasciitilde{}",
    "^": "\\textasciicircum{}",
  };
  return value
    .replace(/\s+/g, " ")
    .trim()
    .replace(/[\\{}&%$#_~^]/g, (char) => escapes[char]);
}

export function generateBibTeXCitations(items: Item[]): string {
  const usedKeys = new Set<string>();
  return (
    items
      .map((item, index) => {
        const baseKey =
          item.key.replace(/[^a-zA-Z0-9_:.+-]/g, "_") || `edition${index + 1}`;
        let key = baseKey;
        let suffix = 2;
        while (usedKeys.has(key.toLowerCase())) key = `${baseKey}_${suffix++}`;
        usedKeys.add(key.toLowerCase());

        const fields: [string, string | null][] = [
          ["title", item.title || item.shortTitle],
          [
            "editor",
            item.editors.length
              ? item.editors.map(escapeValue).join(" and ")
              : null,
          ],
          ["year", item.year],
          ["address", item.cities.length ? item.cities.join("; ") : null],
          [
            "publisher",
            item.publishers.length ? item.publishers.join("; ") : null,
          ],
          ["volumes", item.volumesCount ? String(item.volumesCount) : null],
        ];
        const lines = fields
          .filter(([, value]) => value?.trim())
          .map(([name, value]) => {
            const escaped = name === "editor" ? value : escapeValue(value!);
            return `  ${name} = {${name === "title" ? `{${escaped}}` : escaped}}`;
          });
        return `@book{${key}${lines.length ? `,\n${lines.join(",\n")}` : ""}\n}`;
      })
      .join("\n\n") + (items.length ? "\n" : "")
  );
}

export function exportCitationsAsBibTeX(
  items: Item[],
  filename = "citations.bib",
): void {
  const blob = new Blob([generateBibTeXCitations(items)], {
    type: "application/x-bibtex;charset=utf-8",
  });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
}
