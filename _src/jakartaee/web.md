---
track: jakartaee
slug: web
title: Servlets and Web Tier
mono: Web
prefix: EW
order: 2
summary: Servlet lifecycle and threading, filters, sessions, JAX-RS and the web tier that Spring MVC builds on.
---
## Intermediate

### Q: Explain the Servlet lifecycle, and why must a servlet be thread-safe? {theory}
The container manages a servlet in three phases:

1. **`init(ServletConfig)`:** called once, when the servlet is first loaded (at startup if `load-on-startup` is set, otherwise on the first request).
2. **`service(request, response)`:** called for every request; `HttpServlet` dispatches it to `doGet`, `doPost` and the others.
3. **`destroy()`:** called once when the application is stopped or undeployed, to release resources.

The container normally creates **one instance per servlet declaration** and calls `service()` from many request threads at the same time. So instance fields are shared by all concurrent requests:

```java
public class QuoteServlet extends HttpServlet {
    private String customerId;          // BUG: shared across requests

    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse res) throws IOException {
        String id = req.getParameter("customerId");   // safe: local variable
        res.getWriter().write(quotes.forCustomer(id));
    }
}
```

Keep request data in local variables or request attributes, make shared fields immutable or thread-safe, and never synchronize `service()` (that serializes all traffic). The same rule applies to Spring MVC controllers, which are singletons: `DispatcherServlet` is itself a servlet.
