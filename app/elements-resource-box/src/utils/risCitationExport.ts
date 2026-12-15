import type { Item } from "../types";

export function generateRISCitations(items: Item[]): string {
  return (
    items
      .map((item) => {
        const lines = ["TY  - BOOK"];
        const add = (tag: string, value: string | null) => {
          const cleaned = value?.replace(/\s+/g, " ").trim();
          if (cleaned) lines.push(`${tag}  - ${cleaned}`);
        };

        add("ID", item.key);
        add("TI", item.title || item.shortTitle);
        item.editors.forEach((editor) => add("ED", editor));
        add("PY", item.year);
        add("CY", item.cities.join("; "));
        add("PB", item.publishers.join("; "));
        lines.push("ER  - ");
        return lines.join("\r\n");
      })
      .join("\r\n\r\n") + (items.length ? "\r\n" : "")
  );
}

export function exportCitationsAsRIS(
  items: Item[],
  filename = "citations.ris",
): void {
  const blob = new Blob([generateRISCitations(items)], {
    type: "application/x-research-info-systems;charset=utf-8",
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
