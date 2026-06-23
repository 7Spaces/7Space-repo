# Profiling Notes

- Measure before optimizing; intuition about bottlenecks is often wrong.
- Python: `cProfile` + `pstats`, or `py-spy` for sampling production processes.
- Node.js: `--prof` or `node --inspect` flamegraphs.
## Memory
- Track object allocation growth across iterations rather than single snapshots.
