export function slugify(input: string): string {
  return input
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9\s-]/g, "")
    .replace(/[\s-]+/g, "-");
}

export function capitalize(input: string): string {
  if (!input) return "";
  return input[0].toUpperCase() + input.slice(1);
}
export function truncate(text: string, maxLen: number, suffix = "..."): string {
  if (text.length <= maxLen) return text;
  if (maxLen <= suffix.length) return suffix.slice(0, maxLen);
  return text.slice(0, maxLen - suffix.length) + suffix;
}
