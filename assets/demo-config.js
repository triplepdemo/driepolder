/* Gemaakt door tools/bouw.py uit content/demo.json en content/chat/. Niet met de hand aanpassen. */
window.DRIEPOLDER_DEMOS = {
 "mitel": {
  "naam": "Mitel",
  "telefoon": "+31850081932",
  "email": "woerd.duck@tpdemo.nl",
  "onderwerp": "[tpdemo] ",
  "chat": "<script>\n(function() {\n  var now = Date.now();\n  var script  = document.createElement('script');\n  script.type = 'text/javascript';\n  script.src = \"https://webchat.mitel.io/bootstrapper.js?accountid%3DMjJlYTI1MTEtYTVkZS00YmU1LWEyZmQtODk0YzJlZjc5NzJm%26chatname%3DQ2hhdCBTZXJ2aWNlZGVzaw%3D%3D%26cacheOverride=\" + now;\n  document.head.appendChild(script);\n})();\n</script>"
 },
 "elevate": {
  "naam": "Elevate",
  "telefoon": "+31857994084",
  "email": "hortensia.duck@tpdemo.nl",
  "chat": "<script>\n(function() {\n    'use strict';\n\n    var s = document.createElement('script');\n    s.src = 'https://pop21-ccs-webchat-api.serverdata.net/script/icr?cid=tpdemo&icr=1b027242-bcde-4dad-ae5a-6b2ca90d5790';\n    s.async = true;\n    document.head.appendChild(s);\n\n})();\n</script>"
 },
 "voca": {
  "naam": "Teams met Voca",
  "telefoon": "+31852106410",
  "email": "tpdemo.kcc@tpdemo.nl",
  "chat": "<script>\nwindow.chatwootSettings = {\"position\":\"right\"};\n\n(function(d,t) {\n  var BASE_URL=\"https://voca-omni.audiocodesaas.com\";\n  var g=d.createElement(t),s=d.getElementsByTagName(t)[0];\n  g.src=BASE_URL+\"/packs/js/sdk.js\";\n  g.defer = true;\n  g.async = true;\n  s.parentNode.insertBefore(g,s);\n  g.onload=function(){\n    window.chatwootSDK.run({\n      websiteToken: 'VmsADp8A1PFiEshbvPCuf4Xt',\n      baseUrl: BASE_URL\n    })\n  }\n})(document,\"script\");\n</script>"
 }
};
