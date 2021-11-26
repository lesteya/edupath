export function formatDuration(minutes: number): string {
  if (minutes < 60) return `${minutes} min`;
  const hrs = Math.floor(minutes / 60);
  const rem = minutes % 60;
  return rem ? `${hrs}h ${rem}m` : `${hrs}h`;
}

export function computeCompletionPercent(done: number, total: number): number {
  if (total <= 0) return 0;
  return Math.min(100, Math.round((done / total) * 100));
}

export function formatStreakLabel(days: number): string {
  if (days <= 0) return "No active streak";
  return days === 1 ? "1 day streak" : `${days} days streak`;
}
