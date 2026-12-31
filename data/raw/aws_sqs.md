# Amazon SQS message quotas

[PDF](https://docs.aws.amazon.com/pdfs/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dg.pdf#quotas-messages "Download PDF")

[RSS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/recent-updates.rss "Subscribe to RSS")

[Markdown](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.md "Download Markdown")

Up-to-date AWS docs, tested procedures, and IAM guardrails via a single setup prompt in your AI coding agent.

Focus mode

Amazon SQS message quotas - Amazon Simple Queue Service

The following table lists quotas related to messages.

| Quota | Description |
| --- | --- |
| Batched message ID | A batched message ID can have up to 80 characters. The following characters are accepted: alphanumeric characters, hyphens (`-`), and underscores (`_`). |
| Message attributes | A message can contain up to 100 metadata attributes. |
| Message batch | A single message batch request can include a maximum of 10 messages. For more<br>information, see [Configuring AmazonSQSBufferedAsyncClient](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-client-side-buffering-request-batching.html#configuring-buffered-async-client) in the [Amazon SQS batch actions](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-batch-api-actions.html)<br>section. |
| Message content | A message can include only XML, JSON, and unformatted text. The following Unicode<br>characters are allowed: `#x9` \| `#xA` \| `#xD` \|<br>`#x20` to `#xD7FF` \| `#xE000` to<br>`#xFFFD` \| `#x10000` to `#x10FFFF`<br>Any characters not included in this list are rejected. For more information, see<br>the [W3C specification for\<br>characters](https://www.w3.org/TR/REC-xml/#charsets). |
| Message group ID | `MessageGroupId` is required for FIFO queues. <br>If you don't provide a `MessageGroupId` when sending a message to a FIFO queue, the action fails. <br>In standard queues, using `MessageGroupId` enables [fair queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fair-queues.html). <br>We recommend that you include a `MessageGroupId` in all messages when using fair queues.<br>The length of<br>`MessageGroupId` is 128 characters. Valid values: alphanumeric characters<br>and punctuation ``(!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~)``. |
| Message retention | By default, a message is retained for 4 days. The minimum is 60 seconds (1 minute).<br> The maximum is 1,209,600 seconds (14 days). |
| Message throughput | **[Standard\**<br>**queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html)**<br>Standard queues support a very high, nearly unlimited number of API calls per second, per action <br>( [`SendMessage`](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_SendMessage.html), [`ReceiveMessage`](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ReceiveMessage.html), or [`DeleteMessage`](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_DeleteMessage.html)). This high throughput makes them ideal for use cases that require processing large volumes of messages quickly, such as real-time data streaming or large-scale applications. While standard queues scale automatically with demand, it is essential to monitor usage patterns to ensure optimal performance, especially in regions with higher workloads. |
| **[FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html)**<br>- Each partition in a FIFO queue is limited to 300 transactions per second, per<br>API action (`SendMessage`, `ReceiveMessage`, and<br>`DeleteMessage`). This limit applies specifically to non-high<br>throughput mode. By switching to high throughput mode, you can surpass this<br>default limit. To<br>enable high-throughput mode, see [Enabling high throughput for FIFO queues in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/enable-high-throughput-fifo.html).<br>  <br>- If you use batching, non-high throughput FIFO queues support up to 3,000<br>messages per second, per API action (`SendMessage`,<br>`ReceiveMessage`, and `DeleteMessage`). The 3,000 messages<br>per second represent 300 API calls, each with a batch of 10 messages.<br>  <br>**[High throughput for\**<br>**FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html)**<br>Amazon SQS FIFO limits are based on the number of API requests, not message limits. For<br>high throughput mode, these API request limits are as follows:<br>**Transaction throughput limits (Non-batching API**<br>**calls)**<br>These limits define how frequently each API operation (such as [SendMessage](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_SendMessage.html), [ReceiveMessage](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ReceiveMessage.html), or [DeleteMessage](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_DeleteMessage.html)) can be performed independently, ensuring efficient system<br>performance within the allowed transactions per second (TPS).<br>The following limits are based on non-batched API calls:<br>- US East (N. Virginia), US West (Oregon), and Europe (Ireland): Up to 70,000<br>transactions per second (TPS).<br>  <br>- US East (Ohio) and Europe (Frankfurt): Up to 19,000 TPS.<br>  <br>- Asia Pacific (Mumbai), Asia Pacific (Singapore), Asia Pacific (Sydney),<br>Asia Pacific (Tokyo), and Europe (Spain): Up to 9,000 TPS.<br>  <br>- Europe (London) and South America (São Paulo): Up to 4,500 TPS.<br>  <br>- All other AWS Regions: Default throughput of 2,400 TPS.<br>  <br>**Maximizing throughput with batching**<br>Processes multiple messages in a single API call, which significantly increasing<br>efficiency. Instead of handling each message individually, batching allows you to<br>send, receive, or delete up to 10 messages in a single API request. This reduces the<br>total number of API calls, allowing you to process more messages per second while<br>staying within the transaction limits (TPS) for the region, maximizing throughput and<br>system performance. For more information, see [Increasing throughput using horizontal scaling and action batching with Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-throughput-horizontal-scaling-and-batching.html).<br>The following limits are based on batched API calls:<br>- US East (N. Virginia), US West (Oregon), and Europe (Ireland): Up to 700,000<br>messages per second (10x the non-batch limit of 70,000 TPS).<br>  <br>- US East (Ohio) and Europe (Frankfurt): Up to 190,000 messages per<br>second.<br>  <br>- Asia Pacific (Mumbai), Asia Pacific (Singapore), Asia Pacific (Sydney),<br>Asia Pacific (Tokyo), and Europe (Spain): Up to 90,000 messages per second.<br>  <br>- Europe (London) and South America (São Paulo): Up to 45,000 messages per<br>second.<br>  <br>- All other AWS Regions: Up to 24,000 messages per second.<br>  <br>**Optimizing throughput beyond batching**<br>While batching can greatly increase throughput, it’s important to consider other<br>strategies for optimizing FIFO performance:<br>- **Distribute messages across multiple message group**<br>**IDs** – Since messages within a single group are processed<br>sequentially, distributing your workload across multiple message groups allows for<br>better parallelism and higher overall throughput. For more information, see [Partitions and data distribution for high throughput for SQS FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html#partitions-and-data-distribution). <br>  <br>- **Efficient use of API calls** – Minimize<br>unnecessary API calls, such as frequent visibility changes or repeated message<br>deletions, to optimize the use of your available TPS and improve<br>efficiency.<br>  <br>- **Use long poll receives** – Utilize long polling<br>by setting [`WaitTimeSeconds`](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ReceiveMessage.html#SQS-ReceiveMessage-request-WaitTimeSeconds) in your receive requests to reduce empty<br>responses when no messages are available, lowering unnecessary API calls and<br>making better use of your TPS quota.<br>  <br>- **Requesting throughput increases** – If<br>your application requires throughput higher than the default limits, request an increase<br>using the [Service Quotas](https://console.aws.amazon.com/servicequotas/home/services/sqs/quotas) console. This can be necessary for high-demand workloads<br>or in regions with lower default limits. To<br>enable high-throughput mode, see [Enabling high throughput for FIFO queues in Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/enable-high-throughput-fifo.html). |
| Message timer | The default (minimum) delay for a message is 0 seconds. The maximum is 15 minutes. |
| Message size | The minimum message size is 1 byte (1 character). The maximum is 1,048,576 bytes<br>(1 MiB).<br>To send messages larger than 1 MiB, you can use the [Amazon SQS Extended Client Library for Java](https://github.com/awslabs/amazon-sqs-java-extended-client-lib) and the [Amazon SQS\<br>Extended Client Library for Python](https://github.com/awslabs/amazon-sqs-python-extended-client-lib). This library allows you to send an Amazon SQS<br>message that contains a reference to a message payload in Amazon S3. The maximum payload<br>size is 2 GB.<br>Note<br>This extended library works only for synchronous clients. |
| Message visibility timeout | The default visibility timeout for a message is 30 seconds. The minimum is 0 seconds. The maximum is 12 hours. |
| Policy information | The maximum quota is 8,192 bytes, 20 statements, 50 principals, or 10 conditions.<br> For more information, see [Amazon SQS policy quotas](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-policies.html). |

[Document Conventions](https://docs.aws.amazon.com/general/latest/gr/docconventions.html)

Standard queue quotas

Policy quotas

### View related pages

Abstracts generated by AI

AWSSimpleQueueService › SQSDeveloperGuide
[Amazon SQS quotas![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/3PfTO2h93GvUw0Z41diQOOZK3Xb64GdVPp7vBnvphKmkDRlMD_u2hw==/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-messages.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Csqs-quotas.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-quotas.html)
Reference Amazon SQS quotas and limits for FIFO and standard queues, including message retention, in-flight caps, throughput thresholds, naming rules, and quota increase requests.

_August 6, 2023_

AWSSimpleQueueService › SQSDeveloperGuide
[Amazon SQS FIFO queue quotas![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/3PfTO2h93GvUw0Z41diQOOZK3Xb64GdVPp7vBnvphKmkDRlMD_u2hw==/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-messages.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-fifo.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-fifo.html)
Reference Amazon SQS FIFO queue quotas including delay times, in-flight message limits, queue naming rules, and tag character limits.

_May 24, 2024_

AWSSimpleQueueService › SQSDeveloperGuide
[Amazon SQS standard queue quotas![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/3PfTO2h93GvUw0Z41diQOOZK3Xb64GdVPp7vBnvphKmkDRlMD_u2hw==/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-messages.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-queues.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-queues.html)
Reference guide for Amazon SQS standard queue quotas, including message limits, queue naming rules, delay settings, in-flight message caps, and tagging constraints.

_August 6, 2023_

- Recommended tasks




















### Learn about











[Amazon SQS FIFO queue quota details![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/3PfTO2h93GvUw0Z41diQOOZK3Xb64GdVPp7vBnvphKmkDRlMD_u2hw==/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-messages.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-fifo.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-fifo.html)



[Amazon SQS endpoint and quota details![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/3PfTO2h93GvUw0Z41diQOOZK3Xb64GdVPp7vBnvphKmkDRlMD_u2hw==/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-messages.html/https:%7C%7Cdocs.aws.amazon.com%7Cgeneral%7Clatest%7Cgr%7Csqs-service.html)](https://docs.aws.amazon.com/general/latest/gr/sqs-service.html)



[AWS Lambda service quotas and limits![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/3PfTO2h93GvUw0Z41diQOOZK3Xb64GdVPp7vBnvphKmkDRlMD_u2hw==/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-messages.html/https:%7C%7Cdocs.aws.amazon.com%7Clambda%7Clatest%7Cdg%7Cgettingstarted-limits.html)](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)



[Amazon SQS FIFO queues manage message ordering and…![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/3PfTO2h93GvUw0Z41diQOOZK3Xb64GdVPp7vBnvphKmkDRlMD_u2hw==/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-messages.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Chigh-throughput-fifo.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html)



[Enable high throughput mode for Amazon SQS FIFO queues![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/3PfTO2h93GvUw0Z41diQOOZK3Xb64GdVPp7vBnvphKmkDRlMD_u2hw==/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-messages.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cenable-high-throughput-fifo.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/enable-high-throughput-fifo.html)

- Did this page help you?


































[Provide feedback](https://docs.aws.amazon.com/feedback/doc-feedback.html?hidden_service_name=SQS&topic_url=https%3A%2F%2Fdocs.aws.amazon.com%2FAWSSimpleQueueService%2Flatest%2FSQSDeveloperGuide%2Fquotas-messages.html)


**Next topic:** [Policy quotas](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-policies.html)

**Previous topic:** [Standard queue quotas](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-queues.html)