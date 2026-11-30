import calendarData from "../data/calendar.json";
import type { CollectionEntry } from "astro:content";

export type CalendarWeek = (typeof calendarData.weeks)[number];

export const calendarWeeks: CalendarWeek[] = calendarData.weeks;

export function getPublishedIds(posts: CollectionEntry<"blog">[]): Set<string> {
  return new Set(posts.map((p) => p.id));
}

export function getWeekNeighbors(
  currentId: string,
  published: Set<string>,
): { prev: CalendarWeek | null; next: CalendarWeek | null } {
  const idx = calendarWeeks.findIndex((w) => w.id === currentId);
  if (idx < 0) return { prev: null, next: null };

  let prev: CalendarWeek | null = null;
  for (let i = idx - 1; i >= 0; i -= 1) {
    if (published.has(calendarWeeks[i].id)) {
      prev = calendarWeeks[i];
      break;
    }
  }

  let next: CalendarWeek | null = null;
  for (let i = idx + 1; i < calendarWeeks.length; i += 1) {
    if (published.has(calendarWeeks[i].id)) {
      next = calendarWeeks[i];
      break;
    }
  }

  return { prev, next };
}

export const chapterLabels: { label: string; weeks: string }[] = [
  { label: "Acme v1", weeks: "w01–w13" },
  { label: "Acme v2", weeks: "w15–w26" },
  { label: "Acme v3", weeks: "w28–w39" },
  { label: "Acme v4", weeks: "w41–w46" },
  { label: "Fleet (F5)", weeks: "w47–w52" },
];