# 0001. Scoring stays in the browser

**Status:** Accepted

## Context

A maturity self-assessment asks leaders to rate their own organization, sometimes candidly. People answer more honestly when they know the answers go nowhere.

## Decision

Questions, scoring and recommendations all run in the page. There is no backend, no analytics and no storage. The page makes no network request except for fonts.

## Consequences

**Gained:** Nothing a visitor enters can leak, and the tool works offline once loaded.

**Accepted:** There is no aggregate data across visitors, and a result is gone when the tab closes unless the visitor saves it.

**Guarded:** A test fails if the page script gains `fetch`, `XMLHttpRequest`, `sendBeacon` or a WebSocket, and another fails if the headline's question count drifts from the questions actually asked.
