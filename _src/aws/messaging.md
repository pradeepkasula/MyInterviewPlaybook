---
track: aws
slug: messaging
title: Messaging and Events
mono: SQS
prefix: AM
order: 5
summary: SQS, SNS, EventBridge and Kinesis for Java services: delivery guarantees, retries, ordering and dead letter queues.
---

## Experienced

### Q: An SQS consumer processes some messages twice, and others end up in the dead letter queue for no obvious reason. Why, and how do you fix it? {scenario}
Both symptoms usually come from the **visibility timeout**. When a consumer receives a message, SQS hides it for the visibility timeout (default 30 seconds). If the consumer does not delete it in time, the message becomes visible again and another consumer receives it, and each receive increments the receive count. When the count passes the redrive policy's `maxReceiveCount`, the message goes to the DLQ even though nothing was wrong with it.

So slow processing gives you duplicates, and repeated slow processing pushes healthy messages into the DLQ.

Fixes:
- Set the visibility timeout to well above the worst processing time (AWS suggests at least six times the Lambda function timeout for Lambda triggers), or extend it during long work with `ChangeMessageVisibility`.
- Delete the message only after processing succeeds, and keep batches small enough to finish in time.
- Make processing **idempotent**, because standard queues are at-least-once even when everything is tuned: store processed message IDs or a business key with a unique constraint.
- With Lambda and batches, enable partial batch responses (`ReportBatchItemFailures`) so one failed message does not make the whole batch retry.
- Use a FIFO queue with deduplication when order and once-only delivery within five minutes matter, and accept its lower throughput.
- Alarm on DLQ depth and age of the oldest message, and keep a redrive process to move fixed messages back.
