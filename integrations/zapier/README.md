# Zapier

Use the official **Apify** app in Zapier.

1. **Schedule by Zapier**: every day.
2. **Apify > Run Actor**: Actor `albamediagroup/alba-tender-radar`, input from [../../tender-radar/input.example.json](../../tender-radar/input.example.json), wait for the run to finish.
3. **Apify > Fetch Dataset Items**: dataset from step 2.
4. **Google Sheets > Create Spreadsheet Row(s)**.

Zapier MCP can also build this for you from a chat in Claude or ChatGPT once your Apify account is connected in Zapier.
