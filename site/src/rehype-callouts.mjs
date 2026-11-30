/** @typedef {import('hast').Root} Root */
/** @typedef {import('hast').Element} Element */

const CALLOUT_TITLES = new Set([
  "tldr",
  "when not to use",
  "architecture",
  "try it",
  "prerequisites",
]);

/**
 * Wrap H2-led sections whose title matches a callout variant.
 * @returns {import('unified').Plugin<[], Root>}
 */
export function rehypeCallouts() {
  return (tree) => {
    const children = tree.children;
    let i = 0;
    while (i < children.length) {
      const node = children[i];
      if (node.type !== "element" || node.tagName !== "h2") {
        i += 1;
        continue;
      }
      const titleText = textContent(node).trim().toLowerCase();
      let variant = null;
      if (titleText === "tldr") variant = "tldr";
      else if (titleText === "when not to use") variant = "caution";
      else if (titleText === "architecture") variant = "tip";
      else if (titleText === "try it") variant = "prereq";
      else if (titleText === "prerequisites") variant = "prereq";
      else if (CALLOUT_TITLES.has(titleText)) variant = "tip";

      if (!variant) {
        i += 1;
        continue;
      }

      const section = [node];
      let j = i + 1;
      while (j < children.length) {
        const next = children[j];
        if (next.type === "element" && next.tagName === "h2") break;
        section.push(next);
        j += 1;
      }

      /** @type {Element} */
      const wrapper = {
        type: "element",
        tagName: "motiondiv",
        properties: {
          className: [`callout`, `callout--${variant}`],
          dataCallout: variant,
        },
        children: section,
      };
      // Use div — motiondiv would be invalid; fix tag
      wrapper.tagName = "div";

      children.splice(i, j - i, wrapper);
      i += 1;
    }
  };
}

/**
 * @param {import('hast').Nodes} node
 */
function textContent(node) {
  if (node.type === "text") return node.value;
  if ("children" in node && node.children) {
    return node.children.map(textContent).join("");
  }
  return "";
}