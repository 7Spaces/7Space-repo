export type LogLevel = "debug" | "info" | "warn" | "error";

const LEVEL_RANK: Record<LogLevel, number> = {
  debug: 10,
  info: 20,
  warn: 30,
  error: 40,
};

export class Logger {
  private level: LogLevel;
  private context: string;

  constructor(context: string, level: LogLevel = "info") {
    this.context = context;
    this.level = level;
  }

  shouldLog(level: LogLevel): boolean {
    return LEVEL_RANK[level] >= LEVEL_RANK[this.level];
  }

  format(level: LogLevel, message: string, meta?: Record<string, unknown>): string {
    const entry = {
      ts: new Date().toISOString(),
      level,
      ctx: this.context,
      msg: message,
      ...(meta ? { meta } : {}),
    };
    return JSON.stringify(entry);
  }
}
