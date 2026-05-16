"""Ported from the in-image builtin registry (was added during
the enrichment phase; this file finishes the migration to a standalone
openqc-io/algo-* repo so the algorithm lives in the catalog like every
other one).

Sandbox: no imports — all logic is pure dict construction on Python
built-ins. See vortex_common.algorithm_executor.validate_template_ast
for the full rule set.
"""


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        backend = ctx.get("backend", "auto") if isinstance(ctx, dict) else "auto"
        return {
            "type": "vqa",
            "backend_id": backend,
            "provider": "vortex",
            "vqa_config": {
                "preset": "vqe-lih",
                "ansatz_type": "ucc",
                "preset_data": {"bond_length": input_data.get("bond_length", 1.546)},
                "parameters": ["theta_0", "theta_1", "theta_2", "theta_3"],
                "initial_params": [0.1, 0.1, 0.1, 0.1],
                "observable": {"type": "hamiltonian", "terms": [
                    {"pauli": "IIII", "qubits": [0, 1, 2, 3], "coefficient": -7.4983},
                    {"pauli": "ZZII", "qubits": [0, 1, 2, 3], "coefficient": 0.1748},
                    {"pauli": "IIZZ", "qubits": [0, 1, 2, 3], "coefficient": 0.1210},
                    {"pauli": "ZIZI", "qubits": [0, 1, 2, 3], "coefficient": 0.1699},
                    {"pauli": "IZIZ", "qubits": [0, 1, 2, 3], "coefficient": 0.1204},
                    {"pauli": "ZIII", "qubits": [0, 1, 2, 3], "coefficient": -0.4347},
                    {"pauli": "IZII", "qubits": [0, 1, 2, 3], "coefficient": -0.4347},
                    {"pauli": "IIZI", "qubits": [0, 1, 2, 3], "coefficient": -0.2218},
                    {"pauli": "IIIZ", "qubits": [0, 1, 2, 3], "coefficient": -0.2218},
                ]},
                "optimizer": input_data.get("optimizer", "COBYLA"),
                "max_iterations": input_data.get("max_iterations", 300),
                "shots_per_iteration": 4096,
            },
        }

    def interpret(self, raw_result, input_data):
        result = raw_result
        return {
            "ground_state_energy": result.get("optimal_cost"),
            "optimal_params": result.get("optimal_params", []),
            "total_iterations": result.get("total_iterations", 0),
        }
