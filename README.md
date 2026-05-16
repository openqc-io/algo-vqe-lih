# VQE - LiH Ground State

Find the ground state energy of the lithium hydride molecule using VQE.

## Provenance

This algorithm was ported from the in-image builtin registry in
`vortex-common/vortex_common/algorithm_executor.py` during the
M-DoD-B (Migration Done) phase. The algorithm itself is unchanged;
it now lives in this standalone repo so it ingests through the
canonical catalog sync pipeline (algorithm.json + template.py at a
pinned commit), like every other algorithm.

## Input

```json
{
  "type": "object",
  "required": [],
  "properties": {
    "bond_length": {
      "type": "number",
      "description": "Li-H bond length in Angstroms (default 1.546)"
    },
    "optimizer": {
      "type": "string",
      "description": "Classical optimizer (default COBYLA)"
    },
    "max_iterations": {
      "type": "number",
      "description": "Max VQE iterations (default 300)"
    }
  }
}
```

## Output

```json
{
  "type": "object",
  "properties": {
    "ground_state_energy": {
      "type": "number"
    },
    "optimal_params": {
      "type": "array"
    },
    "total_iterations": {
      "type": "number"
    }
  }
}
```

## License

Apache-2.0 — see [LICENSE](./LICENSE).
