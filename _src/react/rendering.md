---
track: react
slug: rendering
title: Rendering and Performance
mono: Perf
prefix: RR
order: 2
summary: How rendering works, memoization, large lists, concurrent features and profiling slow screens.
---
## Experienced

### Q: When do useMemo, useCallback and React.memo actually help, and when are they a waste? {theory}
A component re-renders when its state changes or its parent re-renders. Re-rendering is usually cheap; it only matters when a render is expensive or a large subtree re-renders often.

- **`React.memo(Component)`** skips re-rendering a child when its props are shallowly equal to last time.
- **`useCallback(fn, deps)`** keeps the same function identity between renders.
- **`useMemo(() => compute(), deps)`** keeps the same computed value (or object identity) until dependencies change.

They work together: `React.memo` on a child is useless if the parent passes a new inline function or object every render, so you pair it with `useCallback` or `useMemo` for those props.

Worth it when:
- a computation is measurably slow (filtering or sorting thousands of rows, heavy formatting);
- a memoized child is expensive and receives the same props most of the time;
- a value is a dependency of an effect, and a new identity each render would re-run the effect.

A waste when the computation is trivial, the props change every render anyway, or nobody measured. Each memo adds comparison work and complexity. Measure with the React DevTools Profiler first. The React Compiler (React 19 era) adds memoization automatically, which reduces the need to write these by hand.

### Q: Typing in a search box above a 5,000-row table feels laggy. How do you fix it? {scenario}
Every keystroke updates state, re-filters 5,000 rows and re-renders every row, which blocks the input.

Fixes, in the order to try:
1. **Measure** with the React Profiler to confirm that rendering the rows is the cost.
2. **Virtualize the list** with TanStack Virtual or react-window, so only the 20 to 40 visible rows are rendered. This alone usually solves it.
3. **Keep typing responsive** by marking the expensive update as non-urgent: `const deferredQuery = useDeferredValue(query)` and filter on `deferredQuery`, or wrap the filter update in `startTransition`. The input updates immediately while the list catches up.
4. **Memoize** the filtered result with `useMemo` keyed on the query and data, and memoize the row component with `React.memo` with stable props and a stable `key` (an ID, not the index).
5. **Move work to the server** for very large data: debounce input by about 300 ms and query the API with pagination instead of filtering everything in the browser.

Then confirm with the Profiler and an interaction measurement (Interaction to Next Paint) that typing now stays under about 100 ms.

### Q: What are React Server Components, and how do they differ from server-side rendering? {theory}
**Server-side rendering (SSR)** runs your components on the server to produce HTML for the first load, then sends all the component JavaScript to the browser and *hydrates* it so the page becomes interactive. Every component still ships to and runs in the browser.

**React Server Components (RSC)** are components that run **only on the server** (or at build time) and never ship their code to the browser. They can read databases or files directly and send the browser a description of the rendered result. Interactive parts are marked `'use client'` and are hydrated as usual.

```jsx
// Server Component (default in frameworks such as Next.js App Router)
export default async function PolicyPage({ params }) {
  const policy = await db.policy.find(params.id);       // runs on the server only
  return <PolicyView policy={policy}><RenewButton id={policy.id} /></PolicyView>;
}

// RenewButton.jsx
'use client';
export function RenewButton({ id }) { const [busy, setBusy] = useState(false); /* ... */ }
```

Differences to state clearly: RSC reduces the JavaScript sent to the browser and removes client-server data fetching waterfalls; SSR improves first paint but still hydrates everything. They are often used together. Server Components cannot use state, effects or browser APIs, and props passed to client components must be serializable. RSC needs framework support (bundler and server integration), so it is a framework decision, not a component-level trick.

### Q: After a deploy, some users see a blank white screen on certain pages. How do you find the cause and stop it from happening again? {scenario}
A blank screen in a React app usually means an error was thrown during rendering, and with no error boundary React unmounts the whole tree.

Find the cause:
- Check browser error monitoring (Sentry or similar) for new errors since the deploy, with source maps uploaded so stack traces show real file and line names.
- Common causes: data the code assumes is present is `undefined` for some users (`policy.owner.name` when `owner` is null), an API that changed shape, a browser that lacks a newer JavaScript feature, or **chunk load errors**: users with an old `index.html` request JavaScript chunks that the deploy deleted.

Fix and prevent:
- Add **error boundaries** around routes and major widgets so a failure shows a fallback and a retry instead of a white page, and report the error.
- Handle missing data explicitly (optional chaining, validation of API responses with a schema such as Zod).
- For chunk errors: keep previous build assets available for a while after deploying, serve `index.html` with `no-cache`, and on a chunk load failure reload the page once.
- Catch it before users do: end-to-end smoke tests on key pages after each deploy, canary releases, and an alert on the new error rate.
