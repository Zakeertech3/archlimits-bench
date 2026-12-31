* * *

Note

Access to this page requires authorization. You can try [signing in](https://learn.microsoft.com/en-us/azure/api-management/service-limits#) or changing directories.


Access to this page requires authorization. You can try changing directories.


# Understanding Azure API Management service limits

Azure API Management enforces various [limits on resources](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/azure-subscription-service-limits?toc=%2Fazure%2Fapi-management%2Ftoc.json&bc=%2Fazure%2Fapi-management%2Fbreadcrumb%2Ftoc.json#azure-api-management-limits) such as API operations and other entities. This article explains why these limits exist and how to use the service effectively within these constraints.

[Section titled: Why are there service limits?](https://learn.microsoft.com/en-us/azure/api-management/service-limits#why-are-there-service-limits)

## Why are there service limits?

Azure API Management operates on finite physical infrastructure. To ensure reliable performance for all customers, the service enforces limits calibrated based on:

- Azure platform capacity and performance characteristics
- Service tier capabilities
- Typical customer usage patterns

Resource limits are interrelated and tuned to prevent any single aspect from disrupting overall service performance.

[Section titled: Gateway capacity throttling](https://learn.microsoft.com/en-us/azure/api-management/service-limits#gateway-capacity-throttling)

## Gateway capacity throttling

Gateway capacity throttling is a service protection that helps prevent an API Management gateway from becoming overloaded.

Gateway capacity throttling can reject incoming requests with HTTP 429 (Too Many Requests) to protect capacity. An HTTP 429 response by itself doesn't indicate a service incident. If capacity constraints affect your traffic, scale out where your service tier supports it or scale up to a tier with more capable hardware.

For capacity guidance, see [Capacity of an Azure API Management instance](https://learn.microsoft.com/en-us/azure/api-management/api-management-capacity).

[Section titled: Changes to service limits - 2026 update](https://learn.microsoft.com/en-us/azure/api-management/service-limits#changes-to-service-limits---2026-update)

## Changes to service limits - 2026 update

Starting March 2026 and over the following several months, Azure API Management is introducing updated resource limits for instances across all tiers. The limits are shown in the following table.

Note

- Limits are per service instance unless stated otherwise.

- When counting the number of API-related resources (such as API operations and tags), API Management also includes API versions and revisions.


| Entity/Resource | Consumption | Developer | Basic/<br>Basic v2 | Standard/<br>Standard v2 | Premium/<br>Premium v2 |
| --- | --- | --- | --- | --- | --- |
| API operations | 3,000 | 3,000 | 10,000 | 50,000 | 75,000 |
| API tags | 1,500 | 1,500 | 1,500 | 2,500 | 15,000 |
| Named values | 5,000 | 5,000 | 5,000 | 10,000 | 18,000 |
| Loggers | 100 | 100 | 100 | 200 | 400 |
| Products | 100 | 100 | 200 | 500 | 2,000 |
| Subscriptions | N/A | 10,000 | 15,000 | 25,000 | 75,000 |
| Users | N/A | 20,000 | 20,000 | 50,000 | 75,000 |
| User-assigned managed identities | 10 | 10 | 10 | 10 | 10 |
| Workspaces per workspace gateway | N/A | N/A | 301 | 301 | 30 |
| Self-hosted gateways | N/A | 5 | N/A | N/A | 1002 |

1 Currently applies to v2 tiers only.

2 Applies to Premium tier only.

[Section titled: What's changing](https://learn.microsoft.com/en-us/azure/api-management/service-limits#whats-changing)

### What's changing

- Limits in the classic tiers now align with those set in the v2 tiers.
- Limits are enforced for a smaller set of resource types that are directly related to service capacity and performance, such as API operations, tags, products, and subscriptions.

Note

Resource limits could be adjusted over time to reflect the latest service capabilities.

[Section titled: Rollout process](https://learn.microsoft.com/en-us/azure/api-management/service-limits#rollout-process)

### Rollout process

New limits roll out in a phased approach by tier as follows:

| Tier | Expected rollout date |
| --- | --- |
| Consumption<br>Developer<br>Basic<br>Basic v2 | March 15, 2026 |
| Standard<br>Standard v2 | April 15, 2026 |
| Premium<br>Premium v2 | May 15, 2026 |

[Section titled: Limits policy for existing classic tier customers](https://learn.microsoft.com/en-us/azure/api-management/service-limits#limits-policy-for-existing-classic-tier-customers)

### Limits policy for existing classic tier customers

After the new limits take effect, you can continue using your preexisting API Management resources without interruption.

- Existing classic tier services, where current usage exceeds the new limits, are "grandfathered" when the new limits are introduced. (Instances in the v2 tiers are already subject to the new limits.)
- Limits in grandfathered services will be set 10% higher than the customer's observed usage at the time new limits take effect.
- Grandfathering applies per service and service tier.
- Other existing services and new services are subject to the new limits when they take effect.

[Section titled: Manage resources within limits](https://learn.microsoft.com/en-us/azure/api-management/service-limits#manage-resources-within-limits)

## Manage resources within limits

If you're reaching resource limits, you might notice impacts such as being unable to create new resources or update existing ones. You might also experience degraded performance in some service operations.

The following are guidelines to help you manage your resources effectively in these cases.

[Section titled: Improve resource management](https://learn.microsoft.com/en-us/azure/api-management/service-limits#improve-resource-management)

### Improve resource management

- Implement a regular cleanup process for unused resources.
- Use tags effectively to identify resources that you can consolidate or remove.
- Review [capacity metrics](https://learn.microsoft.com/en-us/azure/api-management/api-management-capacity) to understand resource utilization and potential bottlenecks.

[Section titled: Optimize API and operation organization](https://learn.microsoft.com/en-us/azure/api-management/service-limits#optimize-api-and-operation-organization)

### Optimize API and operation organization

When counting API-related resources (such as API operations and tags), API Management also includes API versions and revisions. The following strategies can help when approaching limits for these resources:

- Remove unused API versions or revisions.
- Consolidate or remove operations where appropriate.
- Use API versions and revisions strategically.

[Section titled: Evaluate your service tier](https://learn.microsoft.com/en-us/azure/api-management/service-limits#evaluate-your-service-tier)

### Evaluate your service tier

If you consistently reach resource limits or capacity issues, evaluate your current service tier. Certain limits, such as those for API operations, vary by service tier.

- Consider options to add units or upgrade your tier.
- Consider deploying an additional API Management instance in the current tier.

To evaluate the costs associated with these options, see [Azure API Management pricing](https://azure.microsoft.com/pricing/details/api-management/).

[Section titled: Guidelines for limit increases](https://learn.microsoft.com/en-us/azure/api-management/service-limits#guidelines-for-limit-increases)

## Guidelines for limit increases

In some cases, you might want to increase a service limit. Before requesting a limit increase, note the following guidelines:

- Explore strategies to address the issue proactively before requesting a limit increase. See the preceding section [Manage resources within limits](https://learn.microsoft.com/en-us/azure/api-management/service-limits#manage-resources-within-limits).

- Consider potential impacts of the limit increase on overall service performance and stability. Increasing a limit might affect your service's capacity or increase latency in some service operations.


[Section titled: Requesting a limit increase](https://learn.microsoft.com/en-us/azure/api-management/service-limits#requesting-a-limit-increase)

### Requesting a limit increase

The product team considers requests for limit increases only for customers using services in the following tiers that are designed for medium to large production workloads:

- Standard and Standard v2
- Premium and Premium v2

Requests for limit increases are evaluated on a case-by-case basis and aren't guaranteed. The product team prioritizes Premium and Premium v2 tier customers for limit increases.

To request a limit increase, create a support request from the Azure portal. For more information, see [Azure support plans](https://azure.microsoft.com/support/).

[Section titled: Related content](https://learn.microsoft.com/en-us/azure/api-management/service-limits#related-content)

## Related content

- [Capacity of an API Management instance](https://learn.microsoft.com/en-us/azure/api-management/api-management-capacity)
- [Upgrade and scale an API Management instance](https://learn.microsoft.com/en-us/azure/api-management/upgrade-and-scale)

**Note:** The author created this article with assistance from AI. [Learn more](https://learn.microsoft.com/principles-for-ai-generated-content)

Reading mode disabled

* * *

## Feedback

* * *

## Additional resources

* * *

- Last updated on 08/22/2026