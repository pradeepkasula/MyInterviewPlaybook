---
track: react
slug: hooks
title: State, Props and Hooks
mono: Hk
prefix: RH
order: 1
summary: Props and state, useState, useEffect, custom hooks, data fetching and common hook bugs.
---
## Beginner

### Q: What is the difference between props and state in React? {theory}
- **Props** are inputs a parent passes to a child. The child reads them but must not change them. When the parent re-renders with new props, the child re-renders.
- **State** is data a component owns and changes over time with its setter (`useState`, `useReducer`). Calling the setter schedules a re-render of that component and its children.

```jsx
function PremiumCard({ policy }) {                 // policy is a prop
  const [showBreakdown, setShowBreakdown] = useState(false);   // local state
  return (
    <div>
      <h3>{policy.holder}: {policy.premium}</h3>
      <button onClick={() => setShowBreakdown(s => !s)}>Details</button>
      {showBreakdown && <Breakdown items={policy.items} />}
    </div>
  );
}
```

Rules of thumb: keep state as low in the tree as possible and lift it up only to the nearest common parent that needs it; do not copy props into state (it goes stale when the prop changes); and derive values during render instead of storing them (a total computed from items needs no state).

### Q: What are controlled and uncontrolled components in React forms? {theory}
- **Controlled:** React state is the single source of truth. The input's `value` comes from state and every change goes through `onChange`.
- **Uncontrolled:** the DOM keeps the value. You read it when needed through a ref or the form data on submit, and set only `defaultValue`.

```jsx
// controlled
function PolicySearch() {
  const [query, setQuery] = useState('');
  return <input value={query} onChange={e => setQuery(e.target.value.toUpperCase())} />;
}

// uncontrolled
function UploadForm({ onSubmit }) {
  return (
    <form onSubmit={e => { e.preventDefault(); onSubmit(new FormData(e.currentTarget)); }}>
      <input name="claimId" defaultValue="" />
      <button>Upload</button>
    </form>
  );
}
```

Use controlled inputs when the UI must react to each keystroke: validation as you type, formatting, enabling a button, dependent fields. Uncontrolled inputs are simpler and re-render less, which suits large forms; libraries such as React Hook Form build on them. Do not switch one input between the two (from `value={undefined}` to a string), which React warns about.


## Intermediate

### Q: Why does useEffect run twice in development, and how should you write effects so that this is harmless? {theory}
In development with `<StrictMode>`, React 18+ mounts each component, immediately unmounts it, and mounts it again. It does this on purpose to reveal effects that do not clean up after themselves. Production runs them once.

If running an effect twice causes a bug (two subscriptions, two analytics events, a request whose response overwrites newer data), the effect is missing its cleanup. Write every effect as "start something, and return how to stop it":

```jsx
useEffect(() => {
  const controller = new AbortController();
  fetch(`/api/policies/${id}`, { signal: controller.signal })
    .then(r => r.json())
    .then(setPolicy)
    .catch(e => { if (e.name !== 'AbortError') setError(e); });
  return () => controller.abort();       // cleanup on unmount or when id changes
}, [id]);
```

Also: do not use an effect for things that are not synchronizing with an external system. Derive data during render, and handle user actions (submitting a form, sending an event) in event handlers, not in effects. For data fetching, a library such as TanStack Query or the framework's loader handles caching, deduplication and races for you.

### Q: When should you use Context, and why can it cause unnecessary re-renders? {theory}
Context passes a value to any component below a provider without threading props through every level. It suits values that many components read and that change rarely: the signed-in user, theme, locale, feature flags.

The re-render problem: when a provider's `value` changes, **every component that reads that context re-renders**, even if it uses only a part that did not change. A common mistake makes it worse:

```jsx
// a new object on every render of App, so every consumer re-renders every time
<SessionContext.Provider value={{ user, setUser, cart, setCart }}>
```

Fixes:
- Memoize the value: `const value = useMemo(() => ({ user, setUser }), [user]);`
- Split contexts by how often they change: user and cart in separate providers, and state separate from its setters.
- Keep fast-changing data (form input, mouse position, live prices) out of Context; use local state or a store with selectors (Zustand, Redux Toolkit, `useSyncExternalStore`) so components subscribe only to what they read.

Context is a way to pass values, not a state manager; it does not deduplicate updates or offer selectors.


## Experienced

### Q: Switching quickly between two customer profiles sometimes shows the first customer's data on the second customer's page. What is the bug and how do you fix it? {scenario}
It is a race condition. The component starts a fetch for customer A, the user switches to B, and a second fetch starts. If A's response arrives after B's, `setCustomer(A)` runs last and overwrites the screen with the wrong customer. On a support or insurance screen that is a data-exposure bug, not just a glitch.

Fixes:
- **Cancel or ignore stale requests in the effect cleanup:**

```jsx
useEffect(() => {
  let current = true;
  getCustomer(customerId).then(c => { if (current) setCustomer(c); });
  return () => { current = false; };        // a newer customerId makes the old response stale
}, [customerId]);
```

Using `AbortController` additionally stops the network request.

- **Use a data-fetching library** (TanStack Query, SWR, RTK Query) that keys the cache by `['customer', id]`, so a response can only fill its own key.
- **Reset state on identity change:** render `<CustomerProfile key={customerId} />` so React creates a fresh component for each customer and no old state is shown while loading.
- Add a test that resolves the two requests out of order to keep the bug from coming back.

### Q: A form loses what the user typed whenever its parent re-renders. What causes this, and how do you fix it? {scenario}
React keeps state per component **position and type** in the tree. If either changes, React throws the old component away and mounts a new one with fresh state. Typical causes:

- **A component defined inside another component:**

```jsx
function ClaimPage({ claim }) {
  function NotesForm() {               // a new function type on every render of ClaimPage
    const [text, setText] = useState('');
    return <textarea value={text} onChange={e => setText(e.target.value)} />;
  }
  return <NotesForm />;               // remounts on each parent render, so typing is lost
}
```

Fix: move `NotesForm` to the top level of the module and pass what it needs as props.

- **A changing `key`:** `key={Math.random()}` or a key that includes a timestamp or a value that changes while typing forces a remount. Use a stable ID.
- **Conditional rendering that changes the tree position**, for example `{loading ? <Spinner/> : <Form/>}` during a background refresh, unmounts the form. Keep the form mounted and show loading state inside or next to it.
- **State held in the parent and reset by an effect,** such as `useEffect(() => setDraft(''), [claim])` where `claim` is a new object on every fetch. Depend on `claim.id` instead.

React DevTools can highlight remounts; a component whose state resets on every parent update is the clue.
