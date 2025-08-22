# Mermaid Graph Demo - Generate Code Flowcharts with Copilot Chat

[中文](README_CN.md) | **English**

This demo project demonstrates how to use GitHub Copilot Chat and the vscode-mermaid plugin to generate flowcharts and class diagrams for complex Python code.

## Project Overview

This is a complete e-commerce order processing system that includes the following core features:
- Order management and processing
- Inventory management
- Payment processing
- Shipping services
- Notification services
- Discount calculation
- Order validation

The code design contains various complex call relationships:
- Abstract classes and interface implementations
- Composite pattern
- Strategy pattern
- Multi-level method calls
- Exception handling workflows

## Prerequisites

1. **Install VS Code Extensions**:
   - GitHub Copilot
   - GitHub Copilot Chat
   - [vscode-mermAI](https://marketplace.visualstudio.com/items?itemName=ms-vscode.copilot-mermaid-diagram)

2. **Python Environment**:
   - Python 3.8+
   - No additional dependencies required (uses standard library only)

## Usage

Open the `main.py` file in VS Code, and use the quick command `/uml` directly to generate UML diagrams. However, the diagram generated under default conditions may look quite ugly.
![uml](./images/uml.png)

You can also use the following prompts in Copilot Chat for precise instructions:

### 1. Generate Class Diagram

#### Best Prompt - Class Diagram:
```
@mermAId Please analyze all classes in this Python file and generate a Mermaid class diagram with the following requirements:
1. Include all classes and their relationships (inheritance, composition, dependency)
2. Show important attributes and methods
3. Use different relationship lines to represent inheritance(|-->), composition(--o), dependency(-.->)
4. Mark abstract classes with <<abstract>>
5. Mark enumeration classes with <<enumeration>>
6. Use classDiagram syntax
```

![class diagram](./images/class.png)

### 2. Generate Flowchart

#### Best Prompt - Main Business Process:

```
@mermAId Please generate a detailed Mermaid flowchart for the OrderProcessor.process_order method with the following requirements:
1. Show the complete order processing workflow
2. Include all decision points and exception handling
3. Show interactions with other services
4. Use flowchart TD syntax
5. Use different shapes for different types of operations (diamonds for decisions, rectangles for processing)
```

![flowchart](./images/flowchart.png)

### 3. Generate Sequence Diagram

#### Best Prompt - Sequence Diagram:

```
@mermAId Please generate a Mermaid sequence diagram for the complete order processing workflow with the following requirements:
1. Complete workflow from main function to order completion
2. Show all message passing between objects
3. Include conditional judgments and loops
4. Show asynchronous operations (such as notification sending)
5. Use sequenceDiagram syntax
```

![sequence](./images/sequence.png)

### 4. Generate Component Diagram

#### Best Prompt - Architecture Component Diagram:

```
@mermAId Please generate a Mermaid component diagram based on the code structure, showing:
1. Main components and modules of the system
2. Dependencies between components
3. Interfaces and abstraction layers
4. Use graph TD syntax, with different shapes representing different types of components
```

![component](./images/component.png)

## Recommended Diagram Generation Order

1. **First generate class diagram** - Understand the static structure of the system
2. **Then generate main flowchart** - Understand core business logic
3. **Next generate sequence diagram** - View interactions in time sequence
4. **Finally generate component diagram** - Understand the system from an architectural perspective

## Common Mermaid Syntax Reference

### Class Diagram Syntax
```mermaid
classDiagram
    Class01 <|-- Class02 : Inheritance
    Class03 *-- Class04 : Composition
    Class05 o-- Class06 : Aggregation
    Class07 .. Class08 : Dependency
    Class09 --> Class10 : Association
```

### Flowchart Syntax
```mermaid
flowchart TD
    A[Start] --> B{Decision}
    B -->|Yes| C[Process]
    B -->|No| D[End]
    C --> D
```

### Sequence Diagram Syntax
```mermaid
sequenceDiagram
    participant A as ObjectA
    participant B as ObjectB
    A->>B: Message
    B-->>A: Return
```

## Advanced Tips

### 1. Modular Analysis
For complex code, you can ask Copilot to generate diagrams by modules:

```
@mermAId Please generate a class diagram only for payment-related classes (PaymentProcessor and its subclasses)
```

### 2. Focus on Specific Processes
You can request flowcharts for specific scenarios:

```
@mermAId Please generate a detailed flowchart for the order cancellation process, including inventory release and refund processing
```

### 3. Add Comments and Descriptions
Request detailed comments in diagrams:

```
@mermAId Add detailed comments in the generated flowchart explaining the business meaning of each key step
```