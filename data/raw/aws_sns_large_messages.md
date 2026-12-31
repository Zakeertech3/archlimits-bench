# Publishing large messages with Amazon SNS

[PDF](https://docs.aws.amazon.com/pdfs/sns/latest/dg/sns-dg.pdf#large-message-payloads "Download PDF")

[RSS](https://docs.aws.amazon.com/sns/latest/dg/recent-updates.rss "Subscribe to RSS")

[Markdown](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.md "Download Markdown")

Up-to-date AWS docs, tested procedures, and IAM guardrails via a single setup prompt in your AI coding agent.

Focus mode

Publishing large messages with Amazon SNS - Amazon Simple Notification Service

[How publishing large messages works](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html#large-messages-how-it-works) [Supported configuration](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html#large-messages-supported-configuration) [Setting MaximumMessageSize on existing topics](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html#large-messages-existing-topics) [Configuring your topic for large messages](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html#large-messages-configuring) [Amazon SNS API reference for large messages](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html#large-messages-api-reference) [Endpoint compatibility](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html#large-messages-endpoint-compatibility) [Best practices](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html#large-messages-best-practices)

Amazon SNS supports message payloads up to 1 MiB (1,048,576 bytes) when you configure the
`MaximumMessageSize` topic attribute. By default, topics accept messages up to
256 KiB. Topics with `MaximumMessageSize` set above 256 KiB support Amazon Data
Firehose, Amazon SQS, and AWS Lambda subscriptions, with up to 100 total subscriptions per
topic.

## How publishing large messages works

You can set the `MaximumMessageSize` topic attribute to any integer value
between 1,024 and 1,048,576 bytes. By default, all existing and newly created topics have a
`MaximumMessageSize` of 262,144 bytes (256 KiB).

When you publish a message, Amazon SNS validates the combined size of the message body and
message attributes against the topic's configured `MaximumMessageSize`. If the
combined size exceeds the limit, Amazon SNS returns an `InvalidParameter` error on
publish.

## Supported configuration

When you set `MaximumMessageSize` above 256 KiB, Amazon SNS supports the following
configuration.

**Subscription limits**

The topic supports up to 100 total subscriptions. If you attempt to create additional
subscriptions, Amazon SNS returns an `InvalidParameter` error.

**Supported endpoint types**

Topics with `MaximumMessageSize` above 256 KiB support the following endpoint
types:

- Amazon Data Firehose

- Amazon SQS

- AWS Lambda


Topics with `MaximumMessageSize` at 256 KiB or below also support HTTP/HTTPS,
SMS, email, email-json, and mobile push (application) endpoints.

## Setting MaximumMessageSize on existing topics

You can increase or decrease a topic's `MaximumMessageSize` at any time. After
you change the value, Amazon SNS validates new publish requests against the updated limit.

To set `MaximumMessageSize` above 256 KiB, the topic must have 100 or fewer
total subscriptions, all of which must be supported endpoint types (Amazon Data
Firehose, Amazon SQS, or AWS Lambda). If the topic has unsupported endpoint types or more than 100
subscriptions, Amazon SNS returns an `InvalidParameter` error.

## Configuring your topic for large messages

### Using the AWS Management Console

###### To configure your topic to publish larger messages

1. Open the Amazon SNS console at [https://console.aws.amazon.com/sns/home](https://console.aws.amazon.com/sns/home).

2. In the left navigation pane, choose **Topics**.

3. Select your topic and choose **Edit**.

4. Under **Maximum message size**, set your desired limit (up to
    1,024 KiB).

5. Choose **Save changes**.


### Using the AWS CLI

Set `MaximumMessageSize` when creating a new topic:

```

aws sns create-topic \
    --name my-large-message-topic \
    --attributes MaximumMessageSize=1048576
```

Replace `my-large-message-topic` with your topic name and
`1048576` with your desired maximum message size in bytes.

Set `MaximumMessageSize` on an existing topic:

```

aws sns set-topic-attributes \
    --topic-arn arn:aws:sns:us-east-1:123456789012:my-topic \
    --attribute-name MaximumMessageSize \
    --attribute-value 1048576
```

Replace `arn:aws:sns:us-east-1:123456789012:my-topic` with the ARN
of your topic and `1048576` with your desired maximum message size in
bytes.

Verify your topic's current `MaximumMessageSize`. If the attribute
has not been explicitly set, it does not appear in the response, and the topic uses
the default of 262,144 bytes (256 KiB).

```

aws sns get-topic-attributes \
    --topic-arn arn:aws:sns:us-east-1:123456789012:my-topic
```

## Amazon SNS API reference for large messages

Large message support uses existing Amazon SNS APIs. You don't need new API operations.

| API | Change |
| --- | --- |
| `CreateTopic` | Accepts `MaximumMessageSize` in the<br> `Attributes` parameter. Valid range:<br> 1,024–1,048,576 bytes. |
| `SetTopicAttributes` | Accepts `MaximumMessageSize` as an attribute<br> name. |
| `GetTopicAttributes` | Returns `MaximumMessageSize` if the attribute has been<br> explicitly set. If not returned, the topic uses the default of<br> 262,144 bytes (256 KiB). |
| `Publish` | Validates the combined size of the message body and message<br> attributes against the topic's<br> `MaximumMessageSize`. |
| `PublishBatch` | Validates the combined size of all messages in the batch (each<br> message's body and attributes) against the topic's<br> `MaximumMessageSize`. |

## Endpoint compatibility

The following list describes how Amazon SNS delivers your large messages to each
supported endpoint type.

- [Amazon Data\
Firehose](https://docs.aws.amazon.com/firehose/latest/dev/what-is-this-service.html) – Amazon Data Firehose loads streaming data into
data stores and analytics services. It supports records up to 1,000 KiB
(1,024,000 bytes). The delivered message must stay below this limit. The
limit includes Amazon SNS delivery metadata, such as the message ID and
timestamp. Messages that exceed the limit fail delivery. A topic's
`MaximumMessageSize` can be set up to 1,024 KiB (1,048,576
bytes). For this reason, we recommend that you set a lower
`MaximumMessageSize` for topics with Firehose subscriptions. For
the current record size limit, see [Amazon Data Firehose\
quotas](https://docs.aws.amazon.com/firehose/latest/dev/limits.html).

- [Amazon SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html) – Amazon SNS can deliver a message to a subscribed Amazon SQS
queue up to the Amazon SQS maximum supported message size. The queue's own
`MaximumMessageSize` does not apply to messages from Amazon SNS. The
Amazon SNS topic's `MaximumMessageSize` is the effective size limit
for these messages.

- [AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) – Amazon SNS invokes AWS Lambda functions asynchronously.
AWS Lambda supports asynchronous invocation payloads up to 1 MiB. No additional
configuration is required for AWS Lambda subscriptions.


## Best practices

### Configure dead-letter queues

We recommend configuring a dead-letter queue (DLQ) on all subscriptions to handle
failed message delivery. A DLQ captures messages that Amazon SNS can't successfully
deliver to the subscribed endpoint, allowing you to inspect and reprocess them. For
more information, see [Amazon SNS dead-letter queues](https://docs.aws.amazon.com/sns/latest/dg/sns-dead-letter-queues.html).

### Monitor with CloudWatch metrics and alarms

Use CloudWatch metrics to monitor message delivery and set alarms on failed deliveries.
The `NumberOfNotificationsFailed` metric tracks messages that Amazon SNS
can't deliver to subscribed endpoints. Create a CloudWatch alarm on this metric to receive
alerts when delivery failures occur. For more information, see [Monitoring Amazon SNS topics using CloudWatch](https://docs.aws.amazon.com/sns/latest/dg/sns-monitoring-using-cloudwatch.html).

### Publishing messages larger than 1 MiB with Amazon S3

To publish messages larger than 1 MiB, use the [Amazon SNS Extended\
Client Library for Java](https://github.com/awslabs/amazon-sns-java-extended-client-lib/) or the [Amazon SNS Extended\
Client Library for Python](https://github.com/awslabs/amazon-sns-python-extended-client-lib) to store payloads in Amazon S3 and publish a reference
through Amazon SNS. These libraries support messages up to 2 GB and are compatible with both
Standard and FIFO topics. For instructions on increasing
`MaximumMessageSize` before choosing this approach, see
[Configuring your topic for large messages](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html#large-messages-configuring).

[Document Conventions](https://docs.aws.amazon.com/general/latest/gr/docconventions.html)

Step 3: Publishing a message

Amazon SNS Extended Client Library for Java

### View related pages

Abstracts generated by AI

Sns › dg
[Amazon SNS Extended Client Library for Python![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Cextended-client-library-python.html)](https://docs.aws.amazon.com/sns/latest/dg/extended-client-library-python.html)
Learn how to use the Amazon SNS Extended Client Library for Python to publish large messages by offloading payloads to Amazon S3, including prerequisites, configuration options, and a full Boto3 code example.

_August 6, 2023_

AWSSimpleQueueService › SQSDeveloperGuide
[Managing large Amazon SQS messages with Extended Client Library and Amazon Simple Storage Service![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Csqs-managing-large-messages.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-managing-large-messages.html)
Learn how to manage large Amazon SQS message payloads between 256 KB and 2 GB using the Extended Client Library for Java and Python with Amazon S3.

_February 6, 2024_

Sns › dg
[Amazon SNS raw message delivery![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/similar/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Csns-large-payload-raw-message-delivery.html)](https://docs.aws.amazon.com/sns/latest/dg/sns-large-payload-raw-message-delivery.html)
Learn how to enable Amazon SNS raw message delivery for SQS, Firehose, and HTTP/S endpoints, stripping JSON metadata and reviewing message format examples and attribute limits.

_August 6, 2023_

- On this page

- Recommended tasks




















### Learn about











[Amazon SQS message quotas and limits![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cquotas-messages.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html)



[Amazon SQS overview and key features![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Cwelcome.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html)



[Amazon SNS Extended Client Library Java usage![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Cextended-client-library-java.html)](https://docs.aws.amazon.com/sns/latest/dg/extended-client-library-java.html)



[managing large SQS message payloads with Extended Client…![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7CAWSSimpleQueueService%7Clatest%7CSQSDeveloperGuide%7Csqs-managing-large-messages.html)](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-managing-large-messages.html)



[Amazon SNS service endpoints and quotas![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7Cgeneral%7Clatest%7Cgr%7Csns.html)](https://docs.aws.amazon.com/general/latest/gr/sns.html)























### How to











[request quota increase for messaging services![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/journey/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7Csms-voice%7Clatest%7Cuserguide%7Cawssupport-spend-threshold.html)](https://docs.aws.amazon.com/sms-voice/latest/userguide/awssupport-spend-threshold.html)

- Recently added to this guide












  - [Send a notification when a CloudWatch alarm fires using an AWS SDK![](https://prod.us-west-2.tcx-beacon.docs.aws.dev/recommendation-beacon/new/impressions/null/giQ7LM3IJ9WMYid4ZFF1eBpUg61KkuzI_JSoAtRnwsNUPC5-yYzmHw==/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Clarge-message-payloads.html/https:%7C%7Cdocs.aws.amazon.com%7Csns%7Clatest%7Cdg%7Cexample_sns_Scenario_CloudWatchAlarmNotification_section.html)](https://docs.aws.amazon.com/sns/latest/dg/example_sns_Scenario_CloudWatchAlarmNotification_section.html)



    _December 19, 2026_


- Did this page help you?


































[Provide feedback](https://docs.aws.amazon.com/feedback/doc-feedback.html?hidden_service_name=SNS&topic_url=https%3A%2F%2Fdocs.aws.amazon.com%2Fsns%2Flatest%2Fdg%2Flarge-message-payloads.html)


**Next topic:** [Amazon SNS Extended Client Library for Java](https://docs.aws.amazon.com/sns/latest/dg/extended-client-library-java.html)

**Previous topic:** [Step 3: Publishing a message](https://docs.aws.amazon.com/sns/latest/dg/sns-publishing.html)