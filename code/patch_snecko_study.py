"""STS-71: add `EnvEpisode.study_snecko(arm)` to a COPY of the self-sts engine (v1.2.0), never the live one.

    python patch_snecko_study.py <copy of the Apotheosis repo>
    CARGO_TARGET_DIR=... cargo build --release -p sts-py --features rng-fix     # in the copy
    # then copy target/release/lib_native.so over sts_env/_native.abi3.so in a copy of the installed package

Arms, applied out of combat (the game is otherwise untouched):
  none        nothing
  draw        hand size +2, no relic (the network sees 7 cards and nothing else new)
  draw_relic  the Snecko Eye relic and its +2, with its Confusion switched off
  confuse     the Snecko Eye relic without its +2 (Confusion at the start of every fight)
  full        the real Snecko Eye
Every arm also takes Snecko Eye out of the boss relic pool, so no arm can be offered it later.
"""
import sys
from pathlib import Path

repo = Path(sys.argv[1])


def sub(rel: str, old: str, new: str, count: int = 1) -> None:
    p = repo / rel
    s = p.read_text()
    if new in s:
        return
    assert s.count(old) == count, f"{rel}: {s.count(old)} matches of {old!r}"
    p.write_text(s.replace(old, new))


player = "crates/sts-engine/src/characters/abstract_player.rs"
sub(player, "    pub master_hand_size: i32,\n", "    pub master_hand_size: i32,\n    /// STS-71 study only.\n    pub study_no_confusion: bool,\n")
sub(player, "    master_hand_size,\n", "    master_hand_size,\n    study_no_confusion,\n")
sub(player, "            master_hand_size: 5,\n", "            master_hand_size: 5,\n            study_no_confusion: false,\n")

sub("crates/sts-engine/src/relics/snecko_eye.rs", "        // flash: cosmetic\n",
    "        // flash: cosmetic\n        if g.player.study_no_confusion {\n            return;\n        }\n")

sub("crates/sts-py/src/env_episode.rs",
    "    /// Empties every potion slot (`AbstractPlayer.removePotion`",
    """    /// STS-71 study only: gives Snecko Eye, or one half of it (see patch_snecko_study.py).
    fn study_snecko(&mut self, arm: &str) -> PyResult<()> {
        use sts_engine::generated::ids::RelicId;
        use sts_engine::relics::{Relic, instant_obtain_at};
        self.live()?;
        let g = self.slot.game.game_mut();
        if g.player.relics.iter().any(|r| r.id == RelicId::SneckoEye) {
            return Err(PyValueError::new_err("already holds Snecko Eye"));
        }
        g.relic_pools.boss.retain(|&r| r != RelicId::SneckoEye);
        let end = g.player.relics.len();
        match arm {
            "none" => {}
            "draw" => {
                g.player.master_hand_size += 2;
                g.player.game_hand_size += 2;
            }
            "draw_relic" | "confuse" | "full" => {
                g.player.study_no_confusion = arm == "draw_relic";
                instant_obtain_at(g, Relic::make_copy(RelicId::SneckoEye), end, arm != "confuse");
                if arm != "confuse" {
                    g.player.game_hand_size = g.player.master_hand_size;
                }
            }
            _ => return Err(PyValueError::new_err("unknown arm")),
        }
        self.refresh();
        Ok(())
    }

    /// Empties every potion slot (`AbstractPlayer.removePotion`""")
print("patched", repo)
