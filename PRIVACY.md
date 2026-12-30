# Privacy policy: AllRatesToday plugin for Dify

Last updated: 2026-12-30

**Data the plugin stores:** none. It keeps no database, writes no files and logs no user data.

**Data sent to a third party:** each tool call sends an HTTPS request to the AllRatesToday API (`https://allratestoday.com`) with:

- your AllRatesToday API key, in the `Authorization` header
- the tool parameters: currency codes and a bank code

The amount you convert and the text you search for stay inside the plugin. Prompts, conversation content and Dify user identifiers are not sent.

As with any web request, AllRatesToday also receives the IP address of the server that runs the plugin. AllRatesToday handles requests under its own privacy policy: https://allratestoday.com/privacy-policy/

**API key:** your Dify instance stores the key as a plugin credential.

**Contact:** support@allratestoday.com
