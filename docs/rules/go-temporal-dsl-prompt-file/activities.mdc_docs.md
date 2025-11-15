# Documentation: activities.mdc

## File Metadata
- **Path**: `rules/go-temporal-dsl-prompt-file/activities.mdc`
- **Size**: 2,975 bytes (2.91 KB)
- **Lines**: 81
- **Words**: 388
- **Extension**: .mdc
- **Last Modified**: 2025-11-15T08:51:47

## SHA256 Checksum
```
0ddc511be124d2225748c1044a074f765ea910464ded71ae1163102cd3214901
```

## Original Source

```mdc
---
description:
globs:
alwaysApply: false
---
This file provides rules and context for generating or understanding Go code related to Temporal activities within this project with the specific purpose of using a simple DSL to specify workflows.

**Activity Structure and Naming:**

*   Activities should be methods on a struct (e.g., `SampleActivities`).
*   Activity functions must accept `ctx context.Context` as the first argument.
*   Use descriptive names for activities (e.g., `SampleActivity1`, `ProcessOrderActivity`).
*   Follow the typical signature: `func (a *StructName) ActivityName(ctx context.Context, input ArgType) (ResultType, error)`.

**Accessing Activity Info:**

*   Use `activity.GetInfo(ctx)` to retrieve activity metadata like its name.
*   Example: `name := activity.GetInfo(ctx).ActivityType.Name`

**Logging:**

*   You **must** use Temporal `activity.GetLogger(ctx)` for logging within activities.
*   Always include the activity name in log messages for better context.

**Return Values:**

*   Activities must return a result value and an error.
*   Return `nil` for the error upon successful execution.
*   Construct meaningful result values, potentially incorporating information derived during the activity's execution.

**Context Handling:**

*   Ensure the `ctx context.Context` is propagated to any Temporal SDK calls or other functions that require context.

**Best Practices:**

*   Strive to make activities idempotent.
*   Keep activities focused on a single task and relatively short-lived.
*   Avoid embedding complex business logic directly within activities. Orchestrate logic in workflows and utilize activities primarily for side effects or computations.
```go
package dsl

import (
	"context"
	"fmt"

	"go.temporal.io/sdk/activity"
)

type SampleActivities struct {
}

func (a *SampleActivities) SampleActivity1(ctx context.Context, input []string) (string, error) {
	name := activity.GetInfo(ctx).ActivityType.Name
	fmt.Printf("Run %s with input %v \n", name, input)
	return "Result_" + name, nil
}

func (a *SampleActivities) SampleActivity2(ctx context.Context, input []string) (string, error) {
	name := activity.GetInfo(ctx).ActivityType.Name
	fmt.Printf("Run %s with input %v \n", name, input)
	return "Result_" + name, nil
}

func (a *SampleActivities) SampleActivity3(ctx context.Context, input []string) (string, error) {
	name := activity.GetInfo(ctx).ActivityType.Name
	fmt.Printf("Run %s with input %v \n", name, input)
	return "Result_" + name, nil
}

func (a *SampleActivities) SampleActivity4(ctx context.Context, input []string) (string, error) {
	name := activity.GetInfo(ctx).ActivityType.Name
	fmt.Printf("Run %s with input %v \n", name, input)
	return "Result_" + name, nil
}

func (a *SampleActivities) SampleActivity5(ctx context.Context, input []string) (string, error) {
	name := activity.GetInfo(ctx).ActivityType.Name
	fmt.Printf("Run %s with input %v \n", name, input)
	return "Result_" + name, nil
}
```



## High-Level Overview

This is a Markdown Component file.

### Purpose
Contains a specific rule or guideline component that can be included in .cursorrules files.

### Usage
This modular rule can be referenced and included in cursor rules configurations.


## Detailed Walkthrough

### File Analysis
- **Type**: MDC file
- **Character count**: 2,975
- **Line count**: 81
- **Estimated reading time**: 1 minutes

### Content Description
This is a moderate-sized file.


## Performance & Security Notes



## Related Files

Located in directory: `rules/go-temporal-dsl-prompt-file/`

See [folder documentation](./index.md) for related files.


## Usage & Testing

