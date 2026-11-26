# Source Icons

113 colorable icons for AI, technology and news sources. One WOFF2 font, approximately 31 KB. Built for [insAIder](https://insaider.nl/).

## Use the edge CDN

Add this one script tag to your page. It automatically loads the matching CSS and preloads the font from the jsDelivr edge CDN. No local downloads are required:

```html
<script defer src="https://cdn.jsdelivr.net/gh/Cyber-Space-nl/source-icons@v1.0.1/dist/source-icons.js"></script>
```

Then add any icon, for example:

```html
<span class="source-icon si-openai" aria-hidden="true"></span>
```

Icons inherit text `color` and `font-size`. Give the surrounding link or control an accessible name. Browse the complete list and copy markup on the [Source Icons website](https://insaider-source-icons.robedflag16.chatgpt.site/).

## Download and self-host

**[Download Source Icons 1.0.1 (ZIP)](https://github.com/Cyber-Space-nl/source-icons/raw/refs/tags/v1.0.1/dist/source-icons.zip)**

The ZIP contains `source-icons.js`, `source-icons.css`, `source-icons.woff2`, and this explanation. Extract them together. Use `<script defer src="source-icons.js"></script>` or load the CSS directly with `<link rel="stylesheet" href="source-icons.css">`. Both the CSS and font must remain alongside the script.

## Rights and source information

The font combines third-party brand marks; it is not a collection of original logo designs. The font and artwork do **not** have a blanket MIT or CC0 license. Some glyphs are derived from Simple Icons, whose default collection dedication is CC0 1.0; others came from publisher websites without confirmed redistribution terms. Some Simple Icons have individual terms. Brand names and trademarks remain their owners' property. Check each icon's terms and brand guidelines for your use.

The project code and documentation are MIT-licensed; this does not grant rights to the third-party artwork or the font derived from it. Per-file origin data for 95 files in the earlier source collection is below; 20 of the original top-source graphics lack per-file provenance, and one transparent image was excluded from the font. The exact source artwork is not included in this compact release; the first Git revision preserves the earlier collection and build script.

<details><summary>Original provenance data</summary>

```json
[
  {
    "file": "si-apple.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Apple",
    "reference": "https://www.apple.com",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-axios.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Axios",
    "reference": "https://github.com/axios/axios-docs/blob/ba35d67160f94419c1b0292831cd1a4b378adb42/assets/logo.svg",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-cursor.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Cursor",
    "reference": "https://cursor.com/brand",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-databricks.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Databricks",
    "reference": "https://www.databricks.com",
    "license": "CC0-1.0 (collection default)",
    "guidelines": "https://brand.databricks.com/Styleguide/Guide/"
  },
  {
    "file": "si-deepl.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "DeepL",
    "reference": "https://www.deepl.com/press.html",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-deepseek.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "DeepSeek",
    "reference": "https://www.deepseek.com",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-elevenlabs.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "ElevenLabs",
    "reference": "https://elevenlabs.io/brand",
    "license": "CC0-1.0 (collection default)",
    "guidelines": "https://elevenlabs.io/brand"
  },
  {
    "file": "si-figma.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Figma",
    "reference": "https://www.figma.com/using-the-figma-brand/",
    "license": "CC0-1.0 (collection default)",
    "guidelines": "https://www.figma.com/using-the-figma-brand/"
  },
  {
    "file": "si-github.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "GitHub",
    "reference": "https://github.com/logos",
    "license": "CC0-1.0 (collection default)",
    "guidelines": "https://github.com/logos"
  },
  {
    "file": "si-googlecloud.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Google Cloud",
    "reference": "https://cloud.google.com",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-ieee.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "IEEE",
    "reference": "https://brand-experience.ieee.org/templates-tools-resources/resources/master-brand-and-logos/",
    "license": "CC0-1.0 (collection default)",
    "guidelines": "https://brand-experience.ieee.org/guidelines/brand-identity/"
  },
  {
    "file": "si-infoq.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "InfoQ",
    "reference": "https://www.infoq.com",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-langchain.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "LangChain",
    "reference": "https://www.langchain.com/langchain",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-lmstudio.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "LM Studio",
    "reference": "https://files.lmstudio.ai/lmstudio_icon2.svg",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-minimax.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "MiniMax",
    "reference": "https://github.com/MiniMax-AI/MiniMax-01/blob/57cf223b177e99636c7711a0f179e9fdc9c38e8a/figures/minimax.svg",
    "license": {
      "type": "custom",
      "url": "https://github.com/simple-icons/simple-icons/pull/13982#issuecomment-3531627803"
    },
    "guidelines": null
  },
  {
    "file": "si-moonshotai.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Moonshot AI",
    "reference": "https://www.moonshot.cn",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-ollama.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Ollama",
    "reference": "https://github.com/ollama/ollama/issues/2152#issuecomment-1905286922",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-openrouter.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "OpenRouter",
    "reference": "https://openrouter.ai",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-perplexity.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Perplexity",
    "reference": "https://www.perplexity.ai",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-qwen.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "QWen",
    "reference": "https://qwen.ai",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-replicate.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Replicate",
    "reference": "https://replicate.com",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-replit.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Replit",
    "reference": "https://repl.it",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-snowflake.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Snowflake",
    "reference": "https://www.snowflake.com/brand-guidelines/",
    "license": "CC0-1.0 (collection default)",
    "guidelines": "https://www.snowflake.com/brand-guidelines/"
  },
  {
    "file": "si-suno.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Suno",
    "reference": "https://suno.com",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-theregister.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "The Register",
    "reference": "https://www.theregister.co.uk",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "si-vercel.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Vercel",
    "reference": "https://vercel.com/geist/brands",
    "license": "CC0-1.0 (collection default)",
    "guidelines": "https://vercel.com/geist/brands"
  },
  {
    "file": "si-zdotai.svg",
    "source": "Simple Icons 16.36.0",
    "brand": "Z.ai",
    "reference": "https://z-cdn.chatglm.cn/z-ai/static/logo.svg",
    "license": "CC0-1.0 (collection default)",
    "guidelines": null
  },
  {
    "file": "source-ahead-of-ai.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://substackcdn.com/image/fetch/$s_!H1CS!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F342e39ec-514c-4b4d-8a76-6acf0cbd8248%2Ffavicon.ico"
  },
  {
    "file": "source-ai-news.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://www.artificialintelligence-news.com/wp-content/uploads/2020/09/cropped-ai-icon-32x32.png"
  },
  {
    "file": "source-nl-ai-coalitie.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://aic4nl.nl/wp-content/uploads/2024/12/cropped-aic4nl-logo-v0.5-32x32.png"
  },
  {
    "file": "source-aleph-alpha.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://aleph-alpha.com/favicon-96x96.png"
  },
  {
    "file": "source-arc.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://storage.ghost.io/c/28/54/2854d6f9-e89b-45f1-9aa3-f33676f42daf/content/images/size/w256h256/2023/03/icons8-robot-208--1--1.png"
  },
  {
    "file": "source-cmu-ml.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://blog.ml.cmu.edu/wp-content/uploads/2018/06/favicon-80x80.png"
  },
  {
    "file": "source-cohere.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://cohere.com/apple-touch-icon.png"
  },
  {
    "file": "source-computable.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://www.computable.nl/wp-content/uploads/2023/06/cropped-favicon-55x55.png"
  },
  {
    "file": "source-cwi.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://www.cwi.nl/static/images/favicon.svg"
  },
  {
    "file": "source-epoch.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://epoch.ai/favicon.svg"
  },
  {
    "file": "source-eu-digital.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://digital-strategy.ec.europa.eu/themes/custom/cnt_theme/images/favicons/ec/favicon.svg"
  },
  {
    "file": "source-ibestuur.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://ibestuur.nl/favicons/ibestuur/favicon-32x32.png"
  },
  {
    "file": "source-interconnects.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://substackcdn.com/image/fetch/$s_!NNek!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F6f0da424-dc5e-43bf-ae0d-56b947e43c23%2Ffavicon.ico"
  },
  {
    "file": "source-lovable.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://lovable.dev/favicon.ico"
  },
  {
    "file": "source-marketingfacts.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://www.marketingfacts.nl/wp-content/themes/webtailor/dist/img/favicon/safari-pinned-tab.svg"
  },
  {
    "file": "source-pika.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://pika.art/icon.svg?icon.3bty87qirfeg8.svg"
  },
  {
    "file": "source-techpolicy-press.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://cdn.sanity.io/images/3tzzh18d/production/9a2224d300c1699fc1b87235aac36318e2c76cec-867x867.png"
  },
  {
    "file": "source-tech-eu.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://tech.eu/v8/favicon-32x32.png"
  },
  {
    "file": "source-tldr-ai.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://tldr.tech/favicon-kf.svg"
  },
  {
    "file": "source-tno.png",
    "source": "Site-icoon van de bron; met behoud van transparantie zwart gemaakt",
    "reference": "https://www.tno.nl/nl/apple-touch-icon.png"
  },
  {
    "file": "si-legacy-adobe.svg",
    "source": "Simple Icons 11.15.0",
    "reference": "https://github.com/simple-icons/simple-icons/tree/11.15.0/icons/adobe.svg",
    "license": "CC0-1.0 (collection default)"
  },
  {
    "file": "si-legacy-amazon.svg",
    "source": "Simple Icons 11.15.0",
    "reference": "https://github.com/simple-icons/simple-icons/tree/11.15.0/icons/amazon.svg",
    "license": "CC0-1.0 (collection default)"
  },
  {
    "file": "si-legacy-canva.svg",
    "source": "Simple Icons 11.15.0",
    "reference": "https://github.com/simple-icons/simple-icons/tree/11.15.0/icons/canva.svg",
    "license": "CC0-1.0 (collection default)"
  },
  {
    "file": "si-legacy-engadget.svg",
    "source": "Simple Icons 11.15.0",
    "reference": "https://github.com/simple-icons/simple-icons/tree/11.15.0/icons/engadget.svg",
    "license": "CC0-1.0 (collection default)"
  },
  {
    "file": "si-legacy-ibm.svg",
    "source": "Simple Icons 11.15.0",
    "reference": "https://github.com/simple-icons/simple-icons/tree/11.15.0/icons/ibm.svg",
    "license": "CC0-1.0 (collection default)"
  },
  {
    "file": "si-legacy-microsoft.svg",
    "source": "Simple Icons 11.15.0",
    "reference": "https://github.com/simple-icons/simple-icons/tree/11.15.0/icons/microsoft.svg",
    "license": "CC0-1.0 (collection default)"
  },
  {
    "file": "si-legacy-microsoftazure.svg",
    "source": "Simple Icons 11.15.0",
    "reference": "https://github.com/simple-icons/simple-icons/tree/11.15.0/icons/microsoftazure.svg",
    "license": "CC0-1.0 (collection default)"
  },
  {
    "file": "reviewed-404-media.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://storage.ghost.io/c/0f/76/0f76b548-bc58-4f25-abc3-3f5ebca07da4/content/images/size/w256h256/format/png/2023/08/favicon-3.svg",
    "method": "randkleur verwijderd; controleren"
  },
  {
    "file": "reviewed-ai2.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://allenai.org/favicon.ico",
    "method": "alpha"
  },
  {
    "file": "reviewed-ai-business.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://aibusiness.com/favicon.ico",
    "method": "randkleur verwijderd; controleren"
  },
  {
    "file": "reviewed-cnbc-tech.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://fm.cnbc.com/applications/cnbc.com/resources/img/CNBC_LOGO_FAVICON_1C_KO_RGB.ico",
    "method": "randkleur verwijderd; controleren"
  },
  {
    "file": "reviewed-comfy.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://substackcdn.com/image/fetch/$s_!1UL3!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fa818d99a-56bb-47b9-a144-434ed0417e7e%2Ffavicon.ico",
    "method": "randkleur verwijderd; controleren"
  },
  {
    "file": "reviewed-emerce.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://www.emerce.nl/content/themes/e-2018/assets/favicon/apple-touch-icon.png",
    "method": "randkleur verwijderd; controleren"
  },
  {
    "file": "reviewed-groq.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://groq.com/favicon.ico",
    "method": "randkleur verwijderd; controleren"
  },
  {
    "file": "reviewed-nist.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://www.nist.gov/themes/custom/nist_www/favicon.ico",
    "method": "alpha"
  },
  {
    "file": "reviewed-nos.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://static.nos.nl/img/favicon/favicon-32x32.png",
    "method": "alpha"
  },
  {
    "file": "reviewed-nrc.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://assets.nrc.nl/static/front/icons/favicon.ico",
    "method": "alpha"
  },
  {
    "file": "reviewed-rathenau.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://www.rathenau.nl/themes/custom/rathenau/images/favicon/favicon-96x96.png",
    "method": "alpha"
  },
  {
    "file": "reviewed-reuters.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://www.reuters.com/apple-touch-icon.png",
    "method": "alpha"
  },
  {
    "file": "reviewed-techradar.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://www.techradar.com/apple-touch-icon.png",
    "method": "randkleur verwijderd; controleren"
  },
  {
    "file": "reviewed-the-batch.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://www.deeplearning.ai/favicon.ico",
    "method": "alpha"
  },
  {
    "file": "reviewed-aisi-uk.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://cdn.prod.website-files.com/663bd486c5e4c81588db7a1d/6851b4a9c117f83c4217e827_AISI%20icon%2032.png",
    "method": "randkleur verwijderd; controleren"
  },
  {
    "file": "reviewed-xai.png",
    "source": "Bronwebsite, icoon naar zwart en transparant omgezet",
    "reference": "https://x.ai/favicon.ico",
    "method": "randkleur verwijderd; controleren"
  },
  {
    "file": "reviewed-agconnect.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://www.agconnect.nl/favicons/agconnect/favicon-32x32.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-ai21.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://www.ai21.com/wp-content/uploads/2026/01/favicon-75x75.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-ap.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://apnews.com/apple-touch-icon.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-bair.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://bair.berkeley.edu/favicon.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-bits-of-freedom.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://www.bitsoffreedom.nl/wp-content/themes/bitsoffreedom/assets/images/favicon/apple-touch-icon-57x57.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-black-forest.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://bfl.ai/favicon.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-bloomberg-ai.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://www.bloomberg.com/favicon-black.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-bright.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://next.cdn.pxr.nl/images/br/favicon/favicon.svg",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-dutch-it-channel.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://www.dutchitchannel.nl/favicon_dic/apple-touch-icon.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-dutch-it-leaders.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://www.dutchitleaders.nl/favicon_dil/apple-touch-icon.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-fal.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://storage.ghost.io/c/0e/15/0e15ee8a-bd95-4b71-9258-950f77f4d196/content/images/size/w256h256/2024/09/Fal-Branding-2024--1-.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-ideogram.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://ideogram.ai/favicon.ico?v=new-brand-20261020",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-itdaily.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://itdaily.be/wp-content/uploads/cropped-admin-ajax-32x32.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-last-week-in-ai.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://substackcdn.com/image/fetch/$s_!R6jD!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fbucketeer-e05bbc84-baa3-437e-9518-adb32be77984.s3.amazonaws.com%2Fpublic%2Fimages%2F1a029de7-67e5-4bd0-89a1-3b0d593ff215%2Ffavicon.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-midjourney.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://updates.midjourney.com/favicon.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-mit-news.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://news.mit.edu/themes/mit/assets/img/favicon/favicon.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-runway.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://runway.com/icon.png?icon.35ps9bmugbe1e.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-semafor-tech.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://www.semafor.com/apple-touch-icon.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-sifted.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://sifted.eu/favicon.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-stanford-hai.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://hai.stanford.edu/favicon.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-techpulse.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://cdn.techpulse.be/2023/04/I0wJm04k-eox0WQ4Z-4mWDKy8W-tp-favicon-2-152x152.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-gradient.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://thegradient.pub/content/images/size/w256h256/2018/02/icon.png",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-the-rundown.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://www.therundown.ai/favicon.ico?favicon.3j7bv152q5_5l.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-understanding-ai.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://substackcdn.com/image/fetch/$s_!Eh5v!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F80f04690-7ee3-44ef-a00d-1da793bac57e%2Ffavicon.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  },
  {
    "file": "reviewed-unite-ai.png",
    "source": "Bronwebsite, naar zwart en transparant omgezet",
    "reference": "https://www.unite.ai/favicon.ico",
    "method": "achtergrond verwijderd; beeldmerk visueel gecontroleerd"
  }
]
```

</details>

<details><summary>MIT license for project code and documentation</summary>

MIT License

Copyright (c) 2026 Source Icons contributors

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

This license applies to project code and documentation only. It does not apply to third-party logos, artwork, or the font generated from them. See RIGHTS.md.

</details>

<details><summary>Simple Icons collection license: CC0 1.0 Universal</summary>

# CC0 1.0 Universal

## Statement of Purpose

The laws of most jurisdictions throughout the world automatically confer exclusive Copyright and Related Rights (defined below) upon the creator and subsequent owner(s) (each and all, an “owner”) of an original work of authorship and/or a database (each, a “Work”).

Certain owners wish to permanently relinquish those rights to a Work for the purpose of contributing to a commons of creative, cultural and scientific works (“Commons”) that the public can reliably and without fear of later claims of infringement build upon, modify, incorporate in other works, reuse and redistribute as freely as possible in any form whatsoever and for any purposes, including without limitation commercial purposes. These owners may contribute to the Commons to promote the ideal of a free culture and the further production of creative, cultural and scientific works, or to gain reputation or greater distribution for their Work in part through the use and efforts of others.

For these and/or other purposes and motivations, and without any expectation of additional consideration or compensation, the person associating CC0 with a Work (the “Affirmer”), to the extent that he or she is an owner of Copyright and Related Rights in the Work, voluntarily elects to apply CC0 to the Work and publicly distribute the Work under its terms, with knowledge of his or her Copyright and Related Rights in the Work and the meaning and intended legal effect of CC0 on those rights.

1. Copyright and Related Rights. A Work made available under CC0 may be protected by copyright and related or neighboring rights (“Copyright and Related Rights”). Copyright and Related Rights include, but are not limited to, the following:
    1. the right to reproduce, adapt, distribute, perform, display, communicate, and translate a Work;
    2. moral rights retained by the original author(s) and/or performer(s);
    3. publicity and privacy rights pertaining to a person’s image or likeness depicted in a Work;
    4. rights protecting against unfair competition in regards to a Work, subject to the limitations in paragraph 4(i), below;
    5. rights protecting the extraction, dissemination, use and reuse of data in a Work;
    6. database rights (such as those arising under Directive 96/9/EC of the European Parliament and of the Council of 11 March 1996 on the legal protection of databases, and under any national implementation thereof, including any amended or successor version of such directive); and
    7. other similar, equivalent or corresponding rights throughout the world based on applicable law or treaty, and any national implementations thereof.

2. Waiver. To the greatest extent permitted by, but not in contravention of, applicable law, Affirmer hereby overtly, fully, permanently, irrevocably and unconditionally waives, abandons, and surrenders all of Affirmer’s Copyright and Related Rights and associated claims and causes of action, whether now known or unknown (including existing as well as future claims and causes of action), in the Work (i) in all territories worldwide, (ii) for the maximum duration provided by applicable law or treaty (including future time extensions), (iii) in any current or future medium and for any number of copies, and (iv) for any purpose whatsoever, including without limitation commercial, advertising or promotional purposes (the “Waiver”). Affirmer makes the Waiver for the benefit of each member of the public at large and to the detriment of Affirmer’s heirs and successors, fully intending that such Waiver shall not be subject to revocation, rescission, cancellation, termination, or any other legal or equitable action to disrupt the quiet enjoyment of the Work by the public as contemplated by Affirmer’s express Statement of Purpose.

3. Public License Fallback. Should any part of the Waiver for any reason be judged legally invalid or ineffective under applicable law, then the Waiver shall be preserved to the maximum extent permitted taking into account Affirmer’s express Statement of Purpose. In addition, to the extent the Waiver is so judged Affirmer hereby grants to each affected person a royalty-free, non transferable, non sublicensable, non exclusive, irrevocable and unconditional license to exercise Affirmer’s Copyright and Related Rights in the Work (i) in all territories worldwide, (ii) for the maximum duration provided by applicable law or treaty (including future time extensions), (iii) in any current or future medium and for any number of copies, and (iv) for any purpose whatsoever, including without limitation commercial, advertising or promotional purposes (the “License”). The License shall be deemed effective as of the date CC0 was applied by Affirmer to the Work. Should any part of the License for any reason be judged legally invalid or ineffective under applicable law, such partial invalidity or ineffectiveness shall not invalidate the remainder of the License, and in such case Affirmer hereby affirms that he or she will not (i) exercise any of his or her remaining Copyright and Related Rights in the Work or (ii) assert any associated claims and causes of action with respect to the Work, in either case contrary to Affirmer’s express Statement of Purpose.

4. Limitations and Disclaimers.
    1. No trademark or patent rights held by Affirmer are waived, abandoned, surrendered, licensed or otherwise affected by this document.
    2. Affirmer offers the Work as-is and makes no representations or warranties of any kind concerning the Work, express, implied, statutory or otherwise, including without limitation warranties of title, merchantability, fitness for a particular purpose, non infringement, or the absence of latent or other defects, accuracy, or the present or absence of errors, whether or not discoverable, all to the greatest extent permissible under applicable law.
    3. Affirmer disclaims responsibility for clearing rights of other persons that may apply to the Work or any use thereof, including without limitation any person’s Copyright and Related Rights in the Work. Further, Affirmer disclaims responsibility for obtaining any necessary consents, permissions or other rights required for any use of the Work.
    4. Affirmer understands and acknowledges that Creative Commons is not a party to this document and has no duty or obligation with respect to this CC0 or use of the Work.

For more information, please see <https://creativecommons.org/publicdomain/zero/1.0>.

</details>
