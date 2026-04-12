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
