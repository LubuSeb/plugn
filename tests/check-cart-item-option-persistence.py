from pathlib import Path


source = Path("common/models/CartItem.php").read_text()

if "$this->key = md5($this->buildCartHashSeed());" not in source:
    raise SystemExit("cart item key is not generated before insert")

if "parent::afterSave($insert, $changedAttributes);" not in source:
    raise SystemExit("afterSave does not call parent cleanly")

if "!parent::afterSave" in source:
    raise SystemExit("afterSave still treats parent::afterSave as a boolean")

if "foreach($this->cartItemOptions" in source or "foreach ($this->cartItemOptions" in source:
    raise SystemExit("submitted cart options are still ignored in favor of relation rows")

required_fragments = [
    "private function buildCartHashSeed()",
    "private function saveSubmittedItemOptions()",
    "private function getNormalizedItemOptions()",
    "foreach ($this->getNormalizedItemOptions() as $itemOption)",
    "$cartItemOption->option_id = $itemOption['option_id'];",
    "$cartItemOption->value_id = $itemOption['value_id'];",
    "$cartItemOption->value = $itemOption['value'];",
    "implode(':', [",
]

for fragment in required_fragments:
    if fragment not in source:
        raise SystemExit(f"missing expected cart option persistence fragment: {fragment}")

if ' .= ":" +' in source:
    raise SystemExit("cart option hash still uses + instead of string-safe concatenation")

print("Cart item option persistence check passed.")
