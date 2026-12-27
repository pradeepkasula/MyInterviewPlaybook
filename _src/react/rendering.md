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
