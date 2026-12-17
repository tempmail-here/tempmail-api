# TempMail.here API v1

Use [TempMail.here](https://tempmail.here/) to test incoming email in applications you control. Start with the [Developer Center](https://tempmail.here/docs/) and create a [Premium API key](https://tempmail.here/account/api-keys/). Send it only over HTTPS as a Bearer token.

```sh
curl --fail --silent --show-error https://tempmail.here/api/v1/usage -H "Authorization: Bearer $TEMPMAIL_KEY"
```

[OpenAPI 3.1](openapi.json) describes the public service. [Synthetic cases](fixtures.json) use paths relative to https://tempmail.here/api/v1 and the same Authorization header. For POST send application/json. Example domains are placeholders. Use a domain returned by your account.

## Coverage

[Python](https://github.com/tempmail-here/tempmail-python) · [Node.js](https://github.com/tempmail-here/tempmail-node) · [PHP](https://github.com/tempmail-here/tempmail-php) · [Go](https://github.com/tempmail-here/tempmail-go) · [Java](https://github.com/tempmail-here/tempmail-java) · [.NET](https://github.com/tempmail-here/tempmail-dotnet) · [Rust](https://github.com/tempmail-here/tempmail-rust) · [Runnable examples](https://github.com/tempmail-here/tempmail-examples)

| Operation | Python & Rust | Node, PHP & Java | Go | .NET |
|---|---|---|---|---|
| GET /usage | usage | usage | Usage | UsageAsync |
| GET /domains | domains | domains | Domains | DomainsAsync |
| GET /inboxes | list_inboxes | listInboxes | ListInboxes | ListInboxesAsync |
| POST /inboxes | create_inbox | createInbox | CreateInbox | CreateInboxAsync |
| GET /inboxes/{id} | get_inbox | getInbox | GetInbox | GetInboxAsync |
| DELETE /inboxes/{id} | delete_inbox | deleteInbox | DeleteInbox | DeleteInboxAsync |
| GET /inboxes/{id}/messages | list_messages | listMessages | ListMessages | ListMessagesAsync |
| GET …/messages/{id} | get_message | getMessage | GetMessage | GetMessageAsync |
| DELETE …/messages/{id} | delete_message | deleteMessage | DeleteMessage | DeleteMessageAsync |
| GET …/messages/{id}/raw | download_raw | downloadRaw | DownloadRaw | DownloadRawAsync |
| GET …/messages/{id}/attachments/{index} | download_attachment | downloadAttachment | DownloadAttachment | DownloadAttachmentAsync |
| Client polling | wait_for_message | waitForMessage | WaitForMessage | WaitForMessageAsync |

Read keys cover GET. Writes require read/write scope. All five possible keys share 10 requests per UTC minute. Successful calls except usage cost one each, including empty pages and downloads. Monthly and annual plans include 200 and 300 calls respectively per UTC month. A lower cap applies across keys. Check resetAt and Retry-After (seconds). An IP limit can also apply. Never repeat a creation automatically after a lost response.

Inboxes sort by descending ID. Messages sort by newest receipt then descending ID. Follow next as before on the same list until null (25 per page). An expired inbox may return inbox_not_found just like an unknown inbox. Never infer ownership from a 404. Deletion ends access. Save original files before expiry and treat their contents as untrusted.

## Verification

Run `pip install -r requirements.txt` and `python check.py`. Pass a downloaded public specification as an argument to check structural drift. See [maintenance and release procedures](MAINTENANCE.md), [contributing](https://github.com/tempmail-here/.github/blob/main/CONTRIBUTING.md) and [MIT](LICENSE). Contact support@tempmail.here with a request ID only.

The error schemas describe the shared v1 error vocabulary. Individual operations use a subset. In particular, usage remains available after monthly exhaustion, and premium_custom_limit only applies to creation with a username. The per-minute limit still applies to usage.
