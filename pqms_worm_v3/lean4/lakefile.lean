import Lake
open Lake DSL

package «worm_v3_formal» where
  version := v!"0.3.0"

@[default_target]
lean_lib «WORMV3» where
  roots := #[`WORMV3]
