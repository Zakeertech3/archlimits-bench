# Quotas and limits

[PDF](https://docs.aws.amazon.com/pdfs/streams/latest/dev/kinesis-dg.pdf#service-sizes-and-limits "Download PDF")

[RSS](https://docs.aws.amazon.com/streams/latest/dev/aks-release-notes.rss "Subscribe to RSS")

[Markdown](https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.md "Download Markdown")

Up-to-date AWS docs, tested procedures, and IAM guardrails via a single setup prompt in your AI coding agent.

Focus mode

Quotas and limits - Amazon Kinesis Data Streams

[API Limits](https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html#kds-api-limits) [Increasing quotas](https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html#increasing-kds-limits)

The following table describes stream and shard quotas and limits for Amazon Kinesis Data Streams.

| Quota | On-demand mode | Provisioned mode |
| --- | --- | --- |
| Number of data<br>streams | There's no upper quota on the number of streams within your AWS account. By default, you<br>can create up to 50 data streams with the On-demand capacity mode. If<br>you require an increase of this quota, raise a [support ticket](https://support.console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase). | There's no upper quota on the number of streams with the<br> provisioned mode within an account. |
| Number of shards | There's no upper limit. Number of shards depends on the<br>amount of data ingested and the level of throughput you<br>require. Kinesis Data Streams automatically scales the<br>number of shards in response to changes in data volume<br>and traffic. | There's no upper limit. The default shard quota is 20,000 shards per AWS account for the following AWS Regions:<br>- _US East (N. Virginia)_<br>  <br>- _US West (Oregon)_<br>  <br>- _Europe (Ireland)_<br>  <br>For all other Regions, the default shard quota is 1,000 or 6,000 shards per AWS account. You can view your account's shard quota and utilization through the Service Quotas console at [https://console.aws.amazon.com/servicequotas/](https://console.aws.amazon.com/servicequotas/).<br>To request an increase to the shard quota, use the Service Quotas console or AWS CLI. For more information, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html). |
| Data stream<br>throughput | By default, new data streams created with the On-demand capacity mode have 4 MB/s of<br> write and 8 MB/s of read throughput. In _US East (N._<br>_Virginia)_, _US West (Oregon)_, and<br> _Europe (Ireland)_ AWS Regions, data streams with<br> the On-demand capacity mode scale up to 10 GB/s of write and 20 GB/s read<br> throughput. For other Regions, data streams with the On-demand capacity mode<br> scale up to 200 MB/s of write and 400 MB/s read throughput. If you require<br> an increase up to 10 GB/s write and 20 GB/s read capacity for these Regions,<br> submit a [support ticket](https://support.console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase). | There is no upper limit. Maximum throughput depends on the<br>number of shards provisioned for the stream. Each shard can<br>support up to 1 MB/sec or 1,000 records/sec write throughput<br>or up to 2 MB/sec or 2,000 records/sec read throughput. If<br>you need more ingest capacity, you can easily scale up the<br>number of shards in the stream using the AWS Management Console or the [UpdateShardCount](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_UpdateShardCount.html) API. |
| Data payload size | The maximum size of the data payload of a record before `base64-encoding` is up to<br>10 MiB. Kinesis is designed to handle intermittent large records (1-10MiB<br>in size) using burst capacity. |
| `GetRecords` transaction size | [GetRecords](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_GetRecords.html) can retrieve up to 10 MB of data per call <br>from a single shard, and up to 10,000 records per call. Each call to `GetRecords` is counted as one read transaction. <br>Each shard can support up to five read transactions per second. Each read transaction can provide up to 10,000 records with an upper quota of 10 MB <br>per transaction. |
| Data read rate per shard | Each shard can support up to a maximum total data read rate of 2 MB per second via [GetRecords](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_GetRecords.html). If a call to `GetRecords` returns <br>10 MB, subsequent calls made within the next 5 seconds throw an exception. |
| Number of registered consumers per data stream | A data stream supports up to 20 registered consumers on On-demand Standard and provisioned streams, and up to 50 on On-demand Advantage. Both enhanced fan-out consumers and queues count against this limit, and queues are supported on On-demand streams only. |
| Switching between provisioned and On-demand modes | For each data stream in your AWS account, you can switch between the On-demand and provisioned capacity modes twice within 24 hours. |
| Streaming tables and Amazon S3 delivery | For quotas and limits that apply to streaming tables and Amazon S3 delivery, see [Delivery quotas and limits](https://docs.aws.amazon.com/streams/latest/dev/data-delivery-quotas.html). | Not supported. Streaming tables and Amazon S3 delivery require On-demand capacity mode. |
| Queues | For quotas and limits that apply to queues, see [Quotas and limits for queues](https://docs.aws.amazon.com/streams/latest/dev/queues-quotas.html). | Not supported. Queues require On-demand capacity mode. |

## API Limits

Like most AWS APIs, Kinesis Data Streams API operations are rate-limited. The following limits apply per
AWS account per Region. For more information on Kinesis Data Streams APIs, see the
[Amazon Kinesis API Reference](https://docs.aws.amazon.com/kinesis/latest/APIReference/).

### KDS control plane API limits

The following section describes limits for the KDS control plane APIs. KDS control plane
APIs let you create and manage your data streams. These limits apply per AWS
account per Region.

| API | API call limit | Per Account/Stream | Description |
| --- | --- | --- | --- |
| **AddTagsToStream** | 5 transactions per second (TPS) | Per Account | 50 tags per data stream |
| **CreateStream** | 5 TPS | Per Account | There is no upper quota on the number of streams you can have in an account. You receive a <br>`LimitExceededException` when making a `CreateStream` request when you try to do one of the following: <br>- Have more than five streams in the `CREATING` state at any point in time.<br>  <br>- Create more shards than are authorized for your account. |
| **DecreaseStreamRetentionPeriod** | 5 TPS | Per Stream | The minimum value of a data stream's retention period is 24<br> hours. |
| **DeleteResourcePolicy** | 5 TPS | Per Account | If you require an increase of this limit, raise a [Support ticket](https://support.console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase). |
| **DeleteStream** | 5 TPS | Per Account |  |
| **DeregisterStreamConsumer** | 5 TPS | Per Stream |  |
| DescribeAccountSettings | 5 TPS | Per account |  |
| **DescribeLimits** | 1 TPS | Per Account |  |
| **DescribeStream** | 10 TPS | Per Account |  |
| **DescribeStreamConsumer** | 20 TPS | Per Stream |  |
| **DescribeStreamSummary** | 20 TPS | Per Account |  |
| **DisableEnhancedMonitoring** | 5 TPS | Per Stream |  |
| **EnableEnhancedMonitoring** | 5 TPS | Per Stream |  |
| **GetResourcePolicy** | 5 TPS | Per Account | If you require an increase of this limit, raise a [Support ticket](https://support.console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase). |
| **IncreaseStreamRetentionPeriod** | 5 TPS | Per Stream | The maximum value of a stream's retention period is 8760 hours<br> (365 days). |
| **ListShards** | 1000 TPS | Per Stream |  |
| **ListStreamConsumers** | 5 TPS | Per Stream |  |
| **ListStreams** | 5 TPS | Per Account |  |
| **ListTagsForStream** | 5 TPS | Per Stream |  |
| **MergeShards** | 5 TPS | Per Stream | Only applicable for provisioned. |
| **PutResourcePolicy** | 5 TPS | Per Account | If you require an increase of this limit, raise a [Support ticket](https://support.console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase). |
| **RegisterStreamConsumer** | 5 TPS | Per Stream | You can register up to 20 consumers per data stream. A given consumer can only be<br> registered with one data stream at a time. Only 5 consumers can be<br> created simultaneously. In other words, you cannot have more than 5<br> consumers in a `CREATING` status at the same time. |
| **RemoveTagsFromStream** | 5 TPS | Per Stream |  |
| **SplitShard** | 5 TPS | Per Stream | Only applicable for provisioned |
| **StartStreamEncryption** |  | Per Stream | You can successfully apply a new AWS KMS key for server-side<br> encryption 25 times in a rolling 24-hour period. |
| **StopStreamEncryption** |  | Per Stream | You can successfully disable server-side encryption 25 times in a<br> rolling 24-hour period. |
| **UpdateShardCount** |  | Per Stream | Only applicable for provisioned. The default limit on number of shards is 10,000.<br> There are additional limits on this API. For more information, see<br> [UpdateShardCount](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_UpdateShardCount.html). |
| **UpdateStreamMode** |  | Per stream | For each data stream in your AWS account, you can<br>switch between the On-demand and provisioned capacity<br>modes twice within 24 hours. |
| **UpdateStreamWarmThroughput** | 5 TPS | Per account | The maximum warm throughput that can be configured is the On-demand mode's data stream throughput limit for the account and Region. |
| UpdateAccountSettings | 5 TPS | Per account | Enable or disable account settings, such as On-demand Advantage mode. |

Control plane API limits

### KDS data plane API limits

The following section describes the limits for the KDS data plane APIs. KDS data
plane APIs enable you to use your data streams for collecting and processing data
records in real time. These limits apply per shard within your data streams.

| API | API call limit | Payload limit | Additional details |
| --- | --- | --- | --- |
| **GetRecords** | 5 TPS | The maximum number of records that can be returned per call is 10,000. The maximum size of data that `GetRecords`<br> can return is 10 MB. | If a call returns this amount of data, subsequent calls made within the next 5 seconds<br> throw `ProvisionedThroughputExceededException`. If there<br> is insufficient provisioned throughput on the stream, subsequent<br> calls made within the next 1 second throw<br> `ProvisionedThroughputExceededException`. |
| **GetShardIterator** | 5 TPS |  | A shard iterator expires 5 minutes after it is returned to the<br> requester. If a GetShardIterator request is made too often, you<br> receive a ProvisionedThroughputExceededException. |
| **PutRecord** | 1000 TPS | Each shard can support writes up to 1,000 records per second, up to a maximum data<br> write total of 10MiB per second. | Kinesis is designed to handle intermittent large records (1-10MiB in size) using burst<br> capacity. |
| **PutRecords** |  | Each PutRecords request can support up to 500 records. Each record in the request can<br> be as large as 10 MiB, up to a limit of 10 MiB for the entire<br> request, including partition keys. Each shard can support writes up<br> to 1,000 records per second, up to a maximum data write total of 1<br> MB per second. | Kinesis is designed to handle intermittent large records (1-10MiB in size) using burst<br> capacity. |
| **SubscribeToShard** | You can make one call to SubscribeToShard per second per<br> registered consumer per shard. |  | If you call SubscribeToShard again with the same ConsumerARN and<br> ShardId within 5 seconds of a successful call, you'll get a<br> ResourceInUseException. |

Data plane API limits

## Increasing quotas

You can use Service Quotas to request an increase for a quota, if the quota is adjustable.
Some requests are automatically resolved, while others are submitted to AWS Support.
You can track the status of a quota increase request that is submitted to AWS Support.
Requests to increase Service Quotas do not receive priority support. If you have an
urgent request, contact AWS Support. For more information, see [What Is\
Service Quotas?](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html)

To request a service quota increase, follow the procedure outlined in [Requesting a Quota Increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html).

[Document Conventions](https://docs.aws.amazon.com/general/latest/gr/docconventions.html)

Terminology and concepts

Complete prerequisites to set up Amazon Kinesis Data Streams

### View related pages

Abstracts generated by AI

Kinesisvideostreams › dg
[Amazon Kinesis Video Streams service quotas![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/cTsS3N3cvl0iQqSJ4_iBJLG29113pMvU5tUWuI-cdCnYVGFOMRsLow==/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cservice-sizes-and-limits.html/https:%7C%7Cdocs.aws.amazon.com%7Ckinesisvideostreams%7Clatest%7Cdg%7Climits.html)](https://docs.aws.amazon.com/kinesisvideostreams/latest/dg/limits.html)
Reference service quotas for Amazon Kinesis Video Streams, including control plane API limits, media API limits, fragment-based throttling, streaming metadata limits, and Producer SDK quotas.

_August 6, 2023_

Streams › dev
[Quotas and limits for queues![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/cTsS3N3cvl0iQqSJ4_iBJLG29113pMvU5tUWuI-cdCnYVGFOMRsLow==/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cservice-sizes-and-limits.html/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cqueues-quotas.html)](https://docs.aws.amazon.com/streams/latest/dev/queues-quotas.html)
Reference quotas and limits for Amazon Kinesis Data Streams queues, including resource quotas, configuration ranges, control plane API limits, and registered consumer sharing.

_November 17, 2026_

Streams › dev
[Delivery quotas and limits![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/cTsS3N3cvl0iQqSJ4_iBJLG29113pMvU5tUWuI-cdCnYVGFOMRsLow==/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cservice-sizes-and-limits.html/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cdata-delivery-quotas.html)](https://docs.aws.amazon.com/streams/latest/dev/data-delivery-quotas.html)
Reference quotas, API limits, and delivery constraints for streaming tables and Amazon S3 delivery in Amazon Kinesis Data Streams, including resource limits and update restrictions.

_August 31, 2026_

- On this page

- Recommended tasks




















### Learn about











[Understand AWS database service comparisons for optimal…![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/cTsS3N3cvl0iQqSJ4_iBJLG29113pMvU5tUWuI-cdCnYVGFOMRsLow==/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cservice-sizes-and-limits.html/https:%7C%7Cdocs.aws.amazon.com%7Cdecision-guides%7Clatest%7Cdecision-guides%7Cdatabases-on-aws-how-to-choose.html)](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/databases-on-aws-how-to-choose.html)



[AWS AppConfig Agent Lambda extension manages feature flags![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/cTsS3N3cvl0iQqSJ4_iBJLG29113pMvU5tUWuI-cdCnYVGFOMRsLow==/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cservice-sizes-and-limits.html/https:%7C%7Cdocs.aws.amazon.com%7Cappconfig%7Clatest%7Cuserguide%7Cappconfig-integration-lambda-extensions.html)](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-integration-lambda-extensions.html)



[Amazon Kinesis Data Streams GetRecords API details![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/cTsS3N3cvl0iQqSJ4_iBJLG29113pMvU5tUWuI-cdCnYVGFOMRsLow==/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cservice-sizes-and-limits.html/https:%7C%7Cdocs.aws.amazon.com%7Ckinesis%7Clatest%7CAPIReference%7CAPI_GetRecords.html)](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_GetRecords.html)



[Amazon Kinesis Data Streams service endpoints and quotas![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/cTsS3N3cvl0iQqSJ4_iBJLG29113pMvU5tUWuI-cdCnYVGFOMRsLow==/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cservice-sizes-and-limits.html/https:%7C%7Cdocs.aws.amazon.com%7Cgeneral%7Clatest%7Cgr%7Cak.html)](https://docs.aws.amazon.com/general/latest/gr/ak.html)



[Lambda's integration with Kinesis Data Streams![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/cTsS3N3cvl0iQqSJ4_iBJLG29113pMvU5tUWuI-cdCnYVGFOMRsLow==/https:%7C%7Cdocs.aws.amazon.com%7Cstreams%7Clatest%7Cdev%7Cservice-sizes-and-limits.html/https:%7C%7Cdocs.aws.amazon.com%7Clambda%7Clatest%7Cdg%7Cwith-kinesis.html)](https://docs.aws.amazon.com/lambda/latest/dg/with-kinesis.html)

- Did this page help you?


































[Provide feedback](https://docs.aws.amazon.com/feedback/doc-feedback.html?hidden_service_name=Kinesis&topic_url=https%3A%2F%2Fdocs.aws.amazon.com%2Fstreams%2Flatest%2Fdev%2Fservice-sizes-and-limits.html)


**Next topic:** [Complete prerequisites to set up Amazon Kinesis Data Streams](https://docs.aws.amazon.com/streams/latest/dev/before-you-begin.html)

**Previous topic:** [Terminology and concepts](https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html)