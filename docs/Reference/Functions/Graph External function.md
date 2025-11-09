# Graph External Function

## getgraph()

**Syntax:**

```omnis
getgraph(window-name, field-number, height, width)
```

The `getgraph()` function returns an Omnis graph for use in a Picture field calculation, allowing you to place pictures of graphs onto reports and windows.

The graph is specified by providing the `field-number` of the Extended area field that holds the graph and the `window-name` containing the field. The window name should be quoted as a string. The `height` and `width` parameters specify the dimensions of the graph in pixels.