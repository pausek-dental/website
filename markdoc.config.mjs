// Markdoc: oznake koje uređivač u Pages CMS-u može spremiti, a Markdoc ih ne prikazuje (ispisao bi ih kao tekst).
// - Gumb „Underline“ sprema <u>…</u>: podcrta se uklanja (na webu se podcrtan tekst zamjenjuje s poveznicom), tekst ostaje.
// - Oznake okvira tipa GitHub („> [!NOTE]“, [!TIP], [!IMPORTANT], [!WARNING], [!CAUTION]): oznaka se uklanja, citat ostaje.
import { defineMarkdocConfig, nodes } from '@astrojs/markdoc/config';

const ocisti = (t) => String(t).replace(/<\/?u>/gi, '').replace(/^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*/i, '');

export default defineMarkdocConfig({
  nodes: {
    text: {
      ...nodes.text,
      transform(node, config) {
        const t = nodes.text.transform ? nodes.text.transform(node, config) : node.attributes.content;
        return typeof t === 'string' ? ocisti(t) : t;
      },
    },
  },
});
