from pathlib import Path

path = Path("trime/app/src/main/java/com/osfans/trime/ime/core/TrimeInputMethodService.kt")
text = path.read_text(encoding="utf-8")
old = '''    // always show InputView since we delegate CandidatesView's visibility to it
    @SuppressLint("MissingSuperCall")
    override fun onEvaluateInputViewShown() = true
'''
new = '''    // Respect Android's "show on-screen keyboard while a physical keyboard is connected" setting.
    // This prevents Trime from forcing the full soft keyboard to appear on HyperOS tablets.
    override fun onEvaluateInputViewShown() = super.onEvaluateInputViewShown()
'''
if old not in text:
    raise SystemExit("Target code was not found. Upstream v3.3.11 may have changed.")
path.write_text(text.replace(old, new, 1), encoding="utf-8")
print(f"Patched: {path}")
