# Quotas for configuring and running a REST API in API Gateway

[PDF](https://docs.aws.amazon.com/pdfs/apigateway/latest/developerguide/apigateway-dg.pdf#api-gateway-execution-service-limits-table "Download PDF")

[RSS](https://docs.aws.amazon.com/apigateway/latest/developerguide/amazon-apigateway-release-notes.rss "Subscribe to RSS")

[Markdown](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-execution-service-limits-table.md "Download Markdown")

Up-to-date AWS docs, tested procedures, and IAM guardrails via a single setup prompt in your AI coding agent.

Focus mode

Quotas for configuring and running a REST API in API Gateway - Amazon API Gateway

[Best practices to reduce your quotas](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-execution-service-limits-table.html#api-gateway-execution-service-limits-best-practices)

The following quotas apply to configuring and running a REST API in Amazon API Gateway. If the quota is per-API, it can
only be increased on specific APIs, not for all the APIs in an account.

For information about account-level quotas
see [Amazon API Gateway quotas](https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html).

| Resource or operation | Default quota | Can be increased |
| --- | --- | --- |
| Public custom domain names per account per Region | 120 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-A93447B8) |
| Private custom domain names per account per Region | 50 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-24E7E662) |
| Regional APIs per Region | 600 | No |
| Edge-optimized APIs per Region | 120 | No |
| Private APIs per account per Region | 600 | No |
| Domain name access associations per account | 100 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-4D98A8A5) |
| Multi-level API mappings per domain | 200 | No |
| Routing rules per domain | 50 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-68B79FF0) |
| Length, in characters, of the URL for an edge-optimized API | 8192 | No |
| Length, in characters, of the URL for a Regional API | 10240 | No |
| Length, in characters, of the URL for a private API | 8192 | No |
| Length, in characters, of API Gateway resource policy | 8192 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-8B81B02C) |
| API keys per account per Region | 10000 | No |
| API Gateway-generated client certificates per account per Region | 60 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-824C9E42) |
| ACM client certificates per account per Region | 500 | No |
| Authorizers per API (AWS Lambda and Amazon Cognito) | 10 | Yes<br>To increase this quota, contact the [AWS Support Center](https://console.aws.amazon.com/support/home#/) |
| Issuers per JWT authorizer | 10 | No |
| Audiences per issuer | 100 | No |
| Additional claims per issuer | 10 | No |
| Size of a JWT authorizer configuration | 350 KB | No |
| Documentation parts per API | 2000 | Yes<br>To increase this quota, contact the [AWS Support Center](https://console.aws.amazon.com/support/home#/) |
| Resources per API | 300 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-01C8A9E0) |
| Stages per API | 10 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-379E48B0) |
| Stage variables per stage | 100 | No |
| Length, in characters, of the key in a stage variable | 64 | No |
| Length, in characters, of the value in a stage variable | 512 | No |
| Usage plans per account per Region | 300 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-E8693075) |
| Usage plans per API key | 10 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-985EB478) |
| VPC links per account per Region | 20 | [Yes](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-A4C7274F) |
| API caching TTL | 300 seconds by default and configurable between 0 and 3600 by an API<br> owner. | Not for the upper bound (3600) |
| Cached response size | 1048576 bytes (1 MB), applied to the compressed response. Cache data encryption might increase the cached size. | No |
| Integration timeout for Regional APIs | 50 milliseconds - 29 seconds for all integration types, including Lambda,<br> Lambda proxy, HTTP, HTTP proxy, and AWS integrations. | [Yes \*](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-E5AE38E3) |
| Integration timeout for edge-optimized APIs | 50 milliseconds - 29 seconds for all integration types, including Lambda,<br> Lambda proxy, HTTP, HTTP proxy, and AWS integrations. | No |
| Integration timeout for private APIs | 50 milliseconds - 29 seconds for all integration types, including Lambda,<br> Lambda proxy, HTTP, HTTP proxy, and AWS integrations. | [Yes \*](https://console.aws.amazon.com/servicequotas/home/services/apigateway/quotas/L-E5AE38E3) |
| Total combined size of all header values, including header names, values, any line terminators, and whitespaces | 20480 Bytes | No |
| Total combined size of all header values for a private API | 8000 Bytes | No |
| Payload size | 10 MB | No |
| Tags per stage | 50 | No |
| Number of iterations in a `#foreach ... #end` loop in mapping<br> templates | 1000 | No |
| Maximum mapping template size | 300 KB | No |
| Access log template size | 3 KB | No |
| Method ARN length | 1600 bytes. If your method contains a path parameter and a client uses a value that exceeds the<br> ARN length, your API will return a `414 Request URI too long` response. | No |
| Method-level throttling settings for a stage in a usage plan | 20 | Yes<br>To increase this quota, contact the [AWS Support Center](https://console.aws.amazon.com/support/home#/) |
| Model size per API | 400 KB | No |
| Number of certificates in a truststore | 1,000 certificates up to 1 MB total object size. | No |
| Idle connection timeout | 310 seconds | No |
| Maximum API definition file size when using [restapi:import](https://docs.aws.amazon.com/apigateway/latest/api/API_ImportRestApi.html) or [restapi:put](https://docs.aws.amazon.com/apigateway/latest/api/API_PutRestApi.html) | 6 MB | No |

\\* You can't set the integration timeout to less than 50 milliseconds. You can raise the integration timeout to
greater than 29 seconds, but this might require a reduction in your Region-level
throttle quota for your account.

## Best practices to reduce your quotas

The following best practices might help reduce your current number of resources to avoid increasing your quota.
Make sure that these suggestions work for your API's architecture.

**APIs per Region**

To reduce the number of APIs per Region, export any unused APIs and then delete them from API Gateway. For more information,
see [Export a REST API from API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-export-api.html).

**Stages per API**

To reduce the number of stages per API, split up your API into multiple APIs.

**Resources per API**

Use `{proxy+}` paths to reduce the number of resources. For more information, see [Set up a proxy integration with a proxy resource](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-set-up-simple-proxy.html).

**API mappings**

To reduce the number of API mappings for a custom domain name, use API mappings with single levels, such
as `/prod`. API mappings with a single level doesn't count towards the API mappings quota.

**Authorizers per API**

To reduce the number of authorizers per API, reuse authorizers across API methods.

**Documentation parts per API**

To reduce the number of documentation parts per API, use `ignore=documentation` when you
import your API. For more information, see [Import API documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-documenting-api-quick-start-import-export.html).

You can also use content inheritance to
allow some documentation parts to inherit content from an API entity of a more general specification. For more
information, see [Representation of API documentation in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-documenting-api-content-representation.html).

**Length, in characters, of API Gateway resource policy**

To reduce the length of a resource policy, use AWS WAFV2 to protect your API. For more information, see
[Use AWS WAF to protect your REST APIs in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-control-access-aws-waf.html).

If your policy contains IP addresses, you can also
use ranges instead of specific values to define IP addresses.

**Usage plans per API key**

To reduce the number of usage plans per API key, use one API key per usage plan, and associate your
usage plan with multiple APIs. We don't recommend sharing one API key across multiple usage plans.

[Document Conventions](https://docs.aws.amazon.com/general/latest/gr/docconventions.html)

Quotas and important notes

HTTP API quotas

### View related pages

Abstracts generated by AI

Apigateway › developerguide
[Quotas for configuring and running an HTTP API in API Gateway![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/F2yULZaIZKNQZPcIIctRHoBGXNKbTRVaX04NkZla0Nl55DlFSfGUag==/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capi-gateway-execution-service-limits-table.html/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Chttp-api-quotas.html)](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-quotas.html)
Reference quotas and default limits for configuring and running an HTTP API in Amazon API Gateway, including routes, integrations, stages, authorizers, and VPC links.

_May 8, 2025_

Apigateway › developerguide
[Quotas for configuring portals in API Gateway![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/F2yULZaIZKNQZPcIIctRHoBGXNKbTRVaX04NkZla0Nl55DlFSfGUag==/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capi-gateway-execution-service-limits-table.html/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capi-gateway-portal-quotas.html)](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-portal-quotas.html)
Reference the default quotas for configuring portals in Amazon API Gateway, including limits for portal products, custom domains, authorizers, and page sizes.

_November 19, 2025_

Apigateway › developerguide
[Quotas for configuring and running a WebSocket in API Gateway![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/F2yULZaIZKNQZPcIIctRHoBGXNKbTRVaX04NkZla0Nl55DlFSfGUag==/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capi-gateway-execution-service-limits-table.html/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capigateway-execution-service-websocket-limits-table.html)](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-execution-service-websocket-limits-table.html)
Reference table of default quotas and limits for configuring and running WebSocket APIs in Amazon API Gateway, including connection rates, message sizes, and timeout values.

_May 8, 2025_

- On this page


- Recommended tasks




















### Learn about











[Application Load Balancer quotas and limits overview![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/F2yULZaIZKNQZPcIIctRHoBGXNKbTRVaX04NkZla0Nl55DlFSfGUag==/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capi-gateway-execution-service-limits-table.html/https:%7C%7Cdocs.aws.amazon.com%7Celasticloadbalancing%7Clatest%7Capplication%7Cload-balancer-limits.html)](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-limits.html)



[Amazon CloudFront default quotas and limits![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/F2yULZaIZKNQZPcIIctRHoBGXNKbTRVaX04NkZla0Nl55DlFSfGUag==/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capi-gateway-execution-service-limits-table.html/https:%7C%7Cdocs.aws.amazon.com%7CAmazonCloudFront%7Clatest%7CDeveloperGuide%7Ccloudfront-limits.html)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html)



[Lambda response streaming details and capabilities![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/F2yULZaIZKNQZPcIIctRHoBGXNKbTRVaX04NkZla0Nl55DlFSfGUag==/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capi-gateway-execution-service-limits-table.html/https:%7C%7Cdocs.aws.amazon.com%7Clambda%7Clatest%7Cdg%7Cconfiguration-response-streaming.html)](https://docs.aws.amazon.com/lambda/latest/dg/configuration-response-streaming.html)



[Explore AWS Lambda function invocation methods![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/F2yULZaIZKNQZPcIIctRHoBGXNKbTRVaX04NkZla0Nl55DlFSfGUag==/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capi-gateway-execution-service-limits-table.html/https:%7C%7Cdocs.aws.amazon.com%7Clambda%7Clatest%7Cdg%7Clambda-invocation.html)](https://docs.aws.amazon.com/lambda/latest/dg/lambda-invocation.html)



[AWS Lambda service quotas and limits![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/F2yULZaIZKNQZPcIIctRHoBGXNKbTRVaX04NkZla0Nl55DlFSfGUag==/https:%7C%7Cdocs.aws.amazon.com%7Capigateway%7Clatest%7Cdeveloperguide%7Capi-gateway-execution-service-limits-table.html/https:%7C%7Cdocs.aws.amazon.com%7Clambda%7Clatest%7Cdg%7Cgettingstarted-limits.html)](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)

- Did this page help you?


































[Provide feedback](https://docs.aws.amazon.com/feedback/doc-feedback.html?hidden_service_name=API+Gateway&topic_url=https%3A%2F%2Fdocs.aws.amazon.com%2Fapigateway%2Flatest%2Fdeveloperguide%2Fapi-gateway-execution-service-limits-table.html)


**Next topic:** [HTTP API quotas](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-quotas.html)

**Previous topic:** [Quotas and important notes](https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html)