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

### Q: How do you build a REST resource with JAX-RS (Jakarta REST)? {coding}
```java
@ApplicationPath("/api")
public class ApiApplication extends Application {}

@Path("/policies")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
@RequestScoped
public class PolicyResource {
    @Inject PolicyService service;

    @GET
    @Path("/{id}")
    public Response get(@PathParam("id") long id) {
        return service.find(id)
                .map(p -> Response.ok(p).build())
                .orElseGet(() -> Response.status(Response.Status.NOT_FOUND).build());
    }

    @POST
    public Response create(@Valid NewPolicy req, @Context UriInfo uri) {
        Policy p = service.create(req);
        return Response.created(uri.getAbsolutePathBuilder().path(String.valueOf(p.id())).build())
                       .entity(p).build();
    }

    @GET
    public List<Policy> search(@QueryParam("status") String status,
                               @DefaultValue("20") @QueryParam("size") int size) {
        return service.search(status, size);
    }
}
```

Other pieces to know: `ExceptionMapper<T>` turns exceptions into responses (the equivalent of `@ControllerAdvice`), `ContainerRequestFilter` and `ContainerResponseFilter` handle cross-cutting concerns like authentication and logging, JSON-B or Jackson does serialization, and the JAX-RS client API calls other services. Implementations include RESTEasy (WildFly, Quarkus) and Jersey.
