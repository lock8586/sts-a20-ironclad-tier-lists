"""STS-98: add `EnvEpisode.set_next_elites(names)` to a COPY of the self-sts engine (v1.2.0), never the live one.

    python elite_pilot_patch.py <copy of the Apotheosis repo>
    CARGO_TARGET_DIR=... cargo build --release -p sts-py --features rng-fix     # in the copy
    # then copy target/release/lib_native.so over sts_env/_native.abi3.so in a copy of the installed package

The engine can already set the next hallway fights (`set_next_monsters`); elite rooms take the head of their own list.
Call it outside an elite room (e.g. at the map choice before one): there, the head is the next elite.
"""
import sys
from pathlib import Path

p = Path(sys.argv[1]) / "crates/sts-py/src/env_episode.rs"
s = p.read_text()
OLD = "    /// Makes `name` the act's boss"
NEW = """    /// STS-98 study only: the next elite fights become `names` (call outside an elite room).
    fn set_next_elites(&mut self, names: Vec<String>) -> PyResult<()> {
        if self.ended {
            return Err(PyRuntimeError::new_err("the episode is over"));
        }
        let ids = names
            .iter()
            .map(|n| {
                EncounterId::from_java_id(n)
                    .ok_or_else(|| PyValueError::new_err(format!("no encounter named {n:?}")))
            })
            .collect::<PyResult<Vec<_>>>()?;
        let g = self.slot.game.game_mut();
        for (i, &id) in ids.iter().enumerate() {
            if i < g.elite_monster_list.len() {
                g.elite_monster_list[i] = id;
            } else {
                g.elite_monster_list.push(id);
            }
        }
        Ok(())
    }

"""
if "fn set_next_elites" not in s:
    assert s.count(OLD) == 1
    p.write_text(s.replace(OLD, NEW + OLD))
print("patched", p)
