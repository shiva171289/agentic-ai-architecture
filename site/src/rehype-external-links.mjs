/**
 * Open external links (http/https) in a new tab with safe rel attributes.
 */
export function rehypeExternalLinks() {
  return (tree) => {
    walk(tree, (node) => {
      if (node.type !== "element" || node.tagName !== "a") return;
      const href = node.properties?.href;
      if (typeof href !== "string") return;
      if (!/^https?:\/\//i.test(href)) return;
      node.properties.target = "_blank";
      node.properties.rel = "noopener noreferrer";
    });
  };
}

function walk(node, fn) {
  fn(node);
  if (node.children) {
    for (const child of node.children) walk(child, fn);
  }
}