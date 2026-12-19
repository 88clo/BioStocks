"""Dec 18 2026: write r.pool_key (and r.programs[i].pool_key) for every company from the shared patient-pool table
(data/indication-pools.json 'indications'), using scripts/pool_map.py. Idempotent: re-running gives the same keys.
A hand-set r.pool_key_fixed wins over the automatic match. Companies with no match (royalty / platform businesses:
INVA, NVAX, KMDA, HALO on Dec 18) get no key and show as 'pool_missing' (low) in the consistency check."""
import importlib.util, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
sp = importlib.util.spec_from_file_location("pool_map", root / "scripts/pool_map.py"); pm = importlib.util.module_from_spec(sp); sp.loader.exec_module(pm)
o = pm.run(apply=True)
print(f"pool keys: {o['mapped']} of {o['n']} companies, {sum(len(v) for v in o['programs'].values())} programs; unmapped: {', '.join(o['unmapped'])}")
