* * *

Note

Access to this page requires authorization. You can try [signing in](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-quotas#) or changing directories.


Access to this page requires authorization. You can try changing directories.


# Service Bus quotas

This section lists basic quotas and throttling thresholds in Azure Service Bus messaging.

[Section titled: Messaging quotas](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-quotas#messaging-quotas)

## Messaging quotas

The following table lists quota information specific to Azure Service Bus messaging. For information about pricing and other quotas for Service Bus, see [Service Bus pricing](https://azure.microsoft.com/pricing/details/service-bus/).

[Section titled: Common limits for all tiers](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-quotas#common-limits-for-all-tiers)

### Common limits for all tiers

The following limits are common across all tiers.

| Quota name | Value | Notes |
| --- | --- | --- |
| Maximum number of namespaces per Azure subscription per region | 1000 (default and maximum) | This limit is based on the `Microsoft.ServiceBus` provider, not based on the tier. Therefore, it's the total number of namespaces across all tiers. Subsequent requests for additional namespaces are rejected. |
| Number of concurrent connections on a namespace | AMQP: 5,000. | Subsequent requests for additional connections are rejected. REST operations don't count toward concurrent TCP connections. |
| Number of concurrent receive requests on a queue, topic, or subscription entity | 5,000 | Subsequent receive requests are rejected with a server busy error. This quota applies to the combined number of concurrent receive operations across all subscriptions on a topic. For more information, see [Throttling when concurrent receive requests exceed the limit](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-throttling#throttling-when-concurrent-receive-requests-exceed-the-limit). |
| Maximum size of any messaging entity path: queue or topic | 260 characters. |  |
| Maximum size of any messaging entity name: namespace, subscription, or subscription rule | 50 characters. |  |
| Maximum size of a message ID | 128 |  |
| Maximum number of session states per messaging entity: queue or subscription | 1,000,000 |  |
| Maximum size of a message session ID | 128 |  |
| Message property size for a queue, topic, or subscription entity | Maximum message property size for each property is 32 KB.<br>Cumulative size of all properties can't exceed 64 KB. This limit applies to the entire header of the brokered message, which has both user properties and system properties, such as sequence number, label, and message ID.<br>Maximum number of header properties in property bag: **byte/int.MaxValue**. | The exception `SerializationException` is generated. |
| Number of SQL filters per topic | 2,000 | Subsequent requests for creation of additional filters on the topic are rejected, and the calling code receives an exception. |
| Number of correlation filters per topic | 100,000 | Subsequent requests for creation of additional filters on the topic are rejected, and the calling code receives an exception. |
| Size of SQL filters or actions | Maximum length of filter condition string: 1,024 (1 K).<br>Maximum length of rule action string: 1,024 (1 K).<br>Maximum number of expressions per rule action: 32. | Subsequent requests for creation of additional filters are rejected, and the calling code receives an exception. |
| Number of shared access authorization rules per namespace, queue, or topic | Maximum number of rules per entity type: 12. <br> Rules that are configured on a Service Bus namespace apply to all types: queues, topics. | Subsequent requests for creation of additional rules are rejected, and the calling code receives an exception. |
| Number of messages per transaction | 100 <br> For both **Send()** and **SendAsync()** operations. | Additional incoming messages are rejected, and the calling code receives an exception with the message: Can't send more than 100 messages in a single transaction. |
| Maximum number of messages deleted in DeleteMessagesAsync call | 500 | The DeleteMessagesAsync API supports deleting up to 500 messages per call. Requests exceeding this limit (e.g., 4000) will throw an ArgumentOutOfRangeException. |
| Maximum number of messages returned in PeekMessagesAsync call | 250 |  |
| Number of virtual network and IP filter rules | 128 |  |

[Section titled: Basic vs. standard vs. premium tiers](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-quotas#basic-vs-standard-vs-premium-tiers)

### Basic vs. standard vs. premium tiers

The following table shows limits that are different for Basic, Standard, and Premium tiers.

| Quota name | Basic | Standard | Premium | Notes |
| --- | --- | --- | --- | --- |
| Queue or topic size | 1, 2, 3, 4 GB, or 5 GB<br>80 GB, if partitioning is enabled. | 1, 2, 3, 4 GB, or 5 GB<br>80 GB, if partitioning is enabled. | 80 GB | You can **configure** and **update after creation** the maximum size. Choose from the supported values shown, up to a maximum of **80 GB**, which is the largest supported value and can't be increased beyond it. Sizes above 5 GB require [partitioning](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-partitioning) on the Basic and Standard tiers. The Premium tier supports 80 GB natively. <br>The total size of all entities in a namespace can't exceed the namespace size limit documented in the next row.<br>Subsequent incoming messages are rejected, and the calling code receives an exception.<br>A large message (size > 1 MB) sent to a queue is counted twice. A large message (size > 1 MB) sent to a topic is counted X + 1 times, where X is the number of subscriptions whose filter condition matches the message. |
| Namespace size | 400 GB | 400 GB | 1 TB per [messaging unit (MU)](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-premium-messaging). | Total size of all entities in a namespace can't exceed this limit. |
| Number of topics or queues per namespace | 10,000 | 10,000 | 1,000 per messaging unit (MU), up to 16,000 per namespace. | Subsequent requests for creation of a new topic or queue on the namespace are rejected. As a result, if configured through the Azure portal, an error message is generated. If called from the management API, the calling code receives an exception. |
| Number of [partitioned topics or queues](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-partitioning) per namespace | 100 | 100 | N/A | Each partitioned queue or topic counts toward the quota of 1,000 entities per namespace. <br>Subsequent requests for creation of a new partitioned topic or queue in the namespace are rejected. As a result, if configured through the Azure portal, an error message is generated. If called from the management API, the exception **QuotaExceededException** is received by the calling code.<br>If you want to have more partitioned entities in a basic or a standard tier namespace, create additional namespaces.<br>The Premium tier uses [namespace-level partitioning](https://learn.microsoft.com/en-us/azure/service-bus-messaging/enable-partitions-premium) instead, which is configured during namespace creation. |
| Number of [Premium namespace partitions](https://learn.microsoft.com/en-us/azure/service-bus-messaging/enable-partitions-premium) | N/A | N/A | 1, 2, or 4 | Set during namespace creation and can't be changed afterward. The number of messaging units must be a multiple of the number of partitions. MUs are distributed equally across partitions. For more information, see [Enable partitioning for a Premium namespace](https://learn.microsoft.com/en-us/azure/service-bus-messaging/enable-partitions-premium). |
| Message size or batch size for a queue, topic, or subscription entity | 256 KB | 256 KB | AMQP protocol: Up to 100 MB for single message.<br>HTTP protocol: Up to 1 MB for single message.<br>All protocols: Up to 1 MB for message batch. | The message size includes the size of properties (system and user) and the size of payload. The size of system properties varies depending on your scenario. Incoming messages that exceed these quotas are rejected, and the calling code receives an exception.<br>For Premium, the default maximum message size per entity is 1 MB. You can increase it up to 100 MB per queue or topic when using AMQP. For more information, see [Large messages support](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-premium-messaging#large-messages-support). |
| Number of subscriptions per topic | 2,000 | 2,000 | 2,000 | Subsequent requests for creating additional subscriptions for the topic are rejected. As a result, if configured through the portal, an error message is shown. If called from the management API, the calling code receives an exception. |
| Operations per second | 1,000 | 1,000 | N/A | Premium doesn't have fixed limitations on the operations per second. The throughput varies depending on the [number of MUs](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-premium-messaging#how-many-messaging-units-are-needed) and the characteristics of the workload. For more information on how the workload impacts the throughput, and how to optimize this, see [Best Practices for performance improvements using Service Bus Messaging](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-performance-improvements). |

Note

The **Number of topics or queues per namespace** limit is a maximum quota, not a performance-sizing target. Namespace requirements depend on the active entity count and workload characteristics. For more information, see [Plan namespace capacity by workload](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-performance-improvements#plan-namespace-capacity-by-workload).

[Section titled: Monitor quota usage and throttling](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-quotas#monitor-quota-usage-and-throttling)

## Monitor quota usage and throttling

Use Azure Monitor metrics to track usage and identify throttling. Some metrics measure usage that you can compare with a quota, while others indicate resource pressure or rejected requests. The following table maps quota and capacity concerns to metric display names and their REST API names.

| Quota or capacity concern | Metric display name | Name in REST API | How to interpret the metric |
| --- | --- | --- | --- |
| Concurrent connections on a namespace | ActiveConnections | `ActiveConnections` | Tracks active connections on the namespace. The metric has no protocol dimension, so it doesn't separate usage for the protocol-specific connection limits. `ConnectionsOpened` and `ConnectionsClosed` track connection activity over time rather than concurrent usage. |
| Queue or topic size | Size | `Size` | Measures the entity size in bytes. Use the `EntityName` dimension to select the queue or topic, and compare its size with its configured maximum size. This metric measures entity storage, not the size of an individual message. |
| Operations per second and Standard tier credit-based throttling | Incoming Requests; Throttled Requests | `IncomingRequests`; `ThrottledRequests` | Tracks request volume and throttled requests. Request counts don't measure credit consumption or remaining credits. Management operations and topic filter evaluations have different credit costs. For details, see [Credit limits](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-throttling#what-are-the-credit-limits). |
| Premium namespace resource capacity | CPU; Memory Usage; Throttled Requests | `NamespaceCpuUsage`; `NamespaceMemoryUsage`; `ThrottledRequests` | CPU and memory percentages help identify resource pressure; throttled requests show when requests are throttled. Premium throughput depends on the allocated resources and workload rather than a fixed operations-per-second quota. See [Throttling in Premium tier](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-throttling#throttling-in-premium-tier). |
| Premium pending checkpoint operations | Pending Checkpoint Operations Count | `PendingCheckpointOperationCount` | Tracks pending checkpoint operations on the namespace. Compare with the messaging-unit-dependent threshold described in [Request metrics](https://learn.microsoft.com/en-us/azure/service-bus-messaging/monitor-service-bus-reference#request-metrics). |

For supported units, dimensions, aggregations, and sampling intervals, see the [Service Bus monitoring data reference](https://learn.microsoft.com/en-us/azure/service-bus-messaging/monitor-service-bus-reference#supported-metrics-for-microsoftservicebusnamespaces). Choose a time range and aggregation appropriate to the metric; counts over a time interval and point-in-time usage have different meanings.

[Section titled: Limits without a dedicated usage metric](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-quotas#limits-without-a-dedicated-usage-metric)

### Limits without a dedicated usage metric

The [supported metric catalog](https://learn.microsoft.com/en-us/azure/service-bus-messaging/monitor-service-bus-reference#supported-metrics-for-microsoftservicebusnamespaces) doesn't list a dedicated usage metric for every quota:

- **Namespace size**: `Size` measures a queue or topic, not total namespace storage usage.
- **Concurrent receive requests**: `ActiveConnections` measures connections, not in-flight receive requests. For the limit and mitigation guidance, see [Throttling when concurrent receive requests exceed the limit](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-throttling#throttling-when-concurrent-receive-requests-exceed-the-limit).
- **Resource counts and configuration limits**: Namespace, queue, topic, subscription, filter, and authorization-rule counts; name lengths; message and property sizes; session-state counts; and per-transaction message counts have no dedicated quota-usage metric in the catalog. Check the relevant resource configuration or operation result against the quota tables.

Use `UserErrors`, `ServerErrors`, and `ThrottledRequests` to identify failed or throttled requests, then inspect the operation's error details to determine the cause. These metrics alone don't identify which quota, if any, a request exceeds.

Reading mode disabled

* * *

## Feedback

* * *

## Additional resources

* * *

- Last updated on 10/14/2026