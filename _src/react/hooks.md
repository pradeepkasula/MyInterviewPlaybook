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
