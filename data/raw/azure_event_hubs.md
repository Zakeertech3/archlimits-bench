* * *

Note

Access to this page requires authorization. You can try [signing in](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-quotas#) or changing directories.


Access to this page requires authorization. You can try changing directories.


# Azure Event Hubs quotas and limits

The following tables provide quotas and limits specific to [Azure Event Hubs](https://azure.microsoft.com/services/event-hubs/). For information about Event Hubs pricing, see [Event Hubs pricing](https://azure.microsoft.com/pricing/details/event-hubs/).

[Section titled: Common limits for all tiers](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-quotas#common-limits-for-all-tiers)

## Common limits for all tiers

The following limits are common across all tiers.

| Limit | Notes | Value |
| --- | --- | --- |
| Size of an event hub name | - | 256 characters |
| Size of a consumer group name | Kafka protocol doesn't require the creation of a consumer group. | Kafka: 256 characters<br>Advanced Message Queuing Protocol (AMQP): 50 characters |
| Number of non-epoch receivers per consumer group | - | 5 |
| Number of authorization rules per namespace | Subsequent requests for authorization rule creation are rejected. | 12 |
| Number of calls to the GetRuntimeInformation method | - | 50 per second per consumer group |
| Number of virtual networks | - | 128 |
| Number of IP Config rules | - | 128 |
| Maximum length of a schema group name |  | 50 |
| Maximum length of a schema name |  | 100 |
| Size in bytes per schema |  | 1 MB |
| Number of properties per schema group |  | 1024 |
| Size in bytes per schema group property key |  | 256 |
| Size in bytes per schema group property value |  | 1024 |
| Number of concurrent receive requests on a hub/topic | Subsequent receive requests are throttled. This quota applies to the combined number of concurrent receive operations across all consumers/consumer groups | 5000 |

[Section titled: Basic vs. standard vs. premium vs. dedicated tiers](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-quotas#basic-vs-standard-vs-premium-vs-dedicated-tiers)

## Basic vs. standard vs. premium vs. dedicated tiers

The following table shows limits that are different for Basic, Standard, Premium, and Dedicated tiers.

Note

- In the table, CU is [capacity unit](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-dedicated-overview), PU is [processing unit](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-scalability#processing-units), and TU is [throughput unit](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-scalability#throughput-units).
- You can configure [TUs](https://learn.microsoft.com/en-us/azure/event-hubs/enable-auto-inflate) for a Basic or Standard tier namespace or [PUs](https://learn.microsoft.com/en-us/azure/event-hubs/configure-processing-units-premium-namespace) for a Premium tier namespace.
- When you [create a dedicated cluster](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-dedicated-cluster-create-portal#create-an-event-hubs-dedicated-cluster), Azure Event Hubs assigns one CU to the cluster. You can scale out by increasing CUs or scale in by decreasing CUs for the cluster. For step-by-step instructions, see [Scale dedicated cluster](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-dedicated-cluster-create-portal#scale-a-dedicated-cluster). To scale beyond 10 CUs, [submit a support request](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-dedicated-cluster-create-portal#submit-a-support-request).

| Limit | Basic | Standard | Premium | Dedicated |
| --- | --- | --- | --- | --- |
| Maximum size of Event Hubs publication | 256 KB | 1 MB | 1 MB | 20 MB |
| Number of consumer groups per event hub | 1 | 20 | 100 | 1,000<br>No limit per CU |
| Number of Kafka consumer groups per namespace | N/A | 1,000 | 1,000 | 1,000 |
| Number of brokered connections per namespace | 100 | 5,000 | 10,000 per PU<br>For example, if the namespace is assigned 4 PUs, the limit is 40,000. | 100,000 per CU |
| Maximum retention period of event data | 1 day | 7 days | 90 days | 90 days |
| Event storage for retention | 84 GB per TU | 84 GB per TU | 1 TB per PU | 10 TB per CU |
| Maximum TUs or PUs or CUs | 40 TUs | 40 TUs | 16 PUs | 10 CUs (more via support request) |
| Number of partitions per event hub | 32 | 32 | 100 per event hub, but there's a limit of 200 per PU at the namespace level.<br> For example, if a namespace is assigned 2 PUs, the limit for total number of partitions in all event hubs in the namespace is 2 \* 200 = 400. | 1,024 per event hub<br> 2,000 per CU |
| Number of namespaces per subscription per region | 1,000 (all tiers) | 1,000 (all tiers) | 1,000 (all tiers) | 1,000 (50 per CU) |
| Number of event hubs per namespace | 10 | 10 | 100 per PU | 1,000 |
| Capture | N/A | Pay per hour | Included | Included |
| Size of compacted event hub | N/A | 1 GB per partition | 250 GB per partition | 250 GB per partition |
| Size of the schema registry (namespace) in megabytes | N/A | 25 | 100 | 1,024 |
| Number of schema groups in a schema registry or namespace | N/A | 1: excluding the default group | 100 <br>1 MB per schema | 1,000<br>1 MB per schema |
| Number of schema versions across all schema groups | N/A | 25 | 1,000 | 10,000 |
| Throughput per unit | Ingress: 1 MB/sec or 1,000 events per second<br>Egress: 2 MB/sec or 4,096 events per second | Ingress: 1 MB/sec or 1,000 events per second<br>Egress: 2 MB/sec or 4,096 events per second | No limits per PU \* | No limits per CU \* |

\\* Depends on factors such as resource allocation, number of partitions, and storage.

Note

You can publish events individually or batched. The publication limit (according to tier) applies regardless of whether it's a single event or a batch. Publishing events larger than the maximum threshold is rejected.

The following table shows the list of features that are available (or not available) in a specific tier of Azure Event Hubs.

| Feature | Basic | Standard | Premium | Dedicated |
| --- | --- | --- | --- | --- |
| Tenancy | Multitenant | Multitenant | Multitenant with resource isolation | Exclusive single tenant |
| Private link | N/A | Yes | Yes | Yes |
| Customer-managed key <br>(bring your own key) | N/A | N/A | Yes | Yes |
| Capture | N/A | Priced separately | Included | Included |
| Dynamic partitions scale-out | N/A | N/A | Yes | Yes |
| Ingress events | Pay per million events | Pay per million events | Included | Included |
| Runtime audit logs | N/A | N/A | Yes | Yes |
| Availability zone | Yes | Yes | Yes | Yes |
| Geo-disaster recovery | N/A | Yes | Yes | Yes |
| Geo-replication | N/A | N/A | Yes | Yes |
| IP firewall | N/A | Yes | Yes | Yes |

Note

_Included_ in the table means the feature is available and there's no separate charge for using it.

[Section titled: Next steps](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-quotas#next-steps)

## Next steps

You can learn more about Event Hubs by visiting the following links:

- [Event Hubs overview](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-about)
- [Auto-inflate](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-auto-inflate)
- [Event Hubs FAQ](https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-faq)

Reading mode disabled

* * *

## Feedback

* * *

## Additional resources

Training

Learning path

[Run high-performance computing (HPC) applications on Azure - Training](https://learn.microsoft.com/en-us/training/paths/run-high-performance-computing-applications-azure/?source=recommendations)

Azure HPC is a purpose-built cloud capability for HPC & AI workload, using leading-edge processors and HPC-class InfiniBand interconnect, to deliver the best application performance, scalability, and value. Azure HPC enables users to unlock innovation, productivity, and business agility, through a highly available range of HPC & AI technologies that can be dynamically allocated as your business and technical needs change. This learning path is a series of modules that help you get started on Azure HPC - you

Certification

[Microsoft Certified: Agentic AI Business Solutions Architect Expert - Certifications](https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-business-solutions-architect/?source=recommendations)

As an AI-first solution architect, you lead the transformation of enterprise operations by envisioning and implementing AI-powered architecture.

* * *

- Last updated on 02/06/2026