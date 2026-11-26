# Type narrowing

Use this file for `unknown`, type guards, discriminated unions, and control-flow narrowing.

## Rules

- Use `unknown` at untrusted boundaries, then narrow before accessing properties.
- Use `typeof`, `instanceof`, `in`, and discriminants for readable guards.
- Return `value is T` from reusable type guards.
- Prefer discriminated unions for known state variants.
- Keep runtime validation separate from compile-time type design.

## Pattern

```ts
function isUser(value: unknown): value is { id: number; name: string } {
	return typeof value === "object" && value !== null && "id" in value && "name" in value;
}
```

## Narrow a dialog element

Suppose an app opens an optional settings dialog only after a save succeeds. In the success
handler, narrow the result of the ID lookup (`HTMLElement | null`) before opening the dialog.
A template may omit the dialog or reuse its ID on a different element.

```ts
function openSettings(): void {
	const dialog = document.getElementById("settings");
	if (dialog instanceof HTMLDialogElement && !dialog.open) {
		dialog.showModal();
	}
}
```

With DOM types and strict null checks enabled, the guard narrows the value to
`HTMLDialogElement`. Call the handler with a closed `<dialog id="settings">` and verify that
it matches `:modal`. Repeat with a `<div id="settings">` and with the ID absent. Both calls
should return safely. See [Chrome's dialog guide](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-components/dialog)
for modal behavior and keyboard dismissal.

## Review check

- Confirm the guard checks enough structure for the properties later used.
- Avoid casts immediately after a weak guard.
