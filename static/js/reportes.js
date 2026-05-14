const xmlData = document.getElementById("xml-data");
const xmlTreeContainer = document.getElementById("xml-tree");

function buildTreeNode(node) {
  const item = document.createElement("li");
  const label = document.createElement("span");
  label.className = "xml-node";

  const childElements = Array.from(node.children);
  const textValue = node.childNodes.length === 1 ? node.textContent.trim() : "";

  label.textContent = textValue ? `${node.tagName}: ${textValue}` : node.tagName;
  item.appendChild(label);

  if (childElements.length > 0) {
    const list = document.createElement("ul");
    childElements.forEach((child) => {
      list.appendChild(buildTreeNode(child));
    });
    item.appendChild(list);
  }

  return item;
}

if (xmlData && xmlTreeContainer) {
  const parser = new DOMParser();
  const xmlDocument = parser.parseFromString(xmlData.value, "application/xml");
  const parseError = xmlDocument.querySelector("parsererror");

  if (parseError) {
    xmlTreeContainer.textContent = "No fue posible interpretar el XML generado.";
  } else {
    const rootList = document.createElement("ul");
    rootList.className = "xml-tree";
    rootList.appendChild(buildTreeNode(xmlDocument.documentElement));
    xmlTreeContainer.appendChild(rootList);
  }
}
