# Mermaid Graph Demo - 通过 Copilot Chat 生成代码流程图

**中文** | [English](README.md)

这个演示项目展示了如何使用 GitHub Copilot Chat 和 vscode-mermaid 插件来生成复杂Python代码的流程图和类图。

## 项目概述

这是一个完整的电商订单处理系统，包含以下核心功能：
- 订单管理和处理
- 库存管理
- 支付处理
- 物流服务
- 通知服务
- 折扣计算
- 订单验证

代码设计包含了多种复杂的调用关系：
- 抽象类和接口实现
- 组合模式
- 策略模式
- 多层次的方法调用
- 异常处理流程

## 前置要求

1. **安装 VS Code 扩展**：
   - GitHub Copilot
   - GitHub Copilot Chat
   - [vscode-mermAI](https://marketplace.visualstudio.com/items?itemName=ms-vscode.copilot-mermaid-diagram)

2. **Python 环境**：
   - Python 3.8+
   - 无需额外依赖包（仅使用标准库）

## 使用方法

在 VS Code 中打开 `main.py` 文件，然后直接使用快捷命令`/uml`即可生成 UML 图。但默认条件生成的图可能会比较丑陋。
![uml](./images/uml.png)


也可以在 Copilot Chat 中使用以下提示词，进行精确说明：

### 1. 生成类图（Class Diagram）

#### 最佳提示词 - 类图：
```
@mermAId 请分析这个Python文件中的所有类，生成一个Mermaid类图，要求：
1. 包含所有的类和它们的关系（继承、组合、依赖）
2. 显示重要的属性和方法
3. 用不同的关系线表示继承(|-->)、组合(--o)、依赖(-.->)
4. 对抽象类使用<<abstract>>标记
5. 对枚举类使用<<enumeration>>标记
6. 使用classDiagram语法
```

![class diagram）](./images/class.png)

### 2. 生成流程图（Flowchart）

#### 最佳提示词 - 主要业务流程：

```
@mermAId 请为OrderProcessor.process_order方法生成一个详细的Mermaid流程图，要求：
1. 展示完整的订单处理流程
2. 包含所有的决策点和异常处理
3. 显示与其他服务的交互
4. 使用flowchart TD语法
5. 用不同的形状表示不同类型的操作（菱形表示判断，矩形表示处理）
```

![flowchart](./images/flowchart.png)


### 3. 生成序列图（Sequence Diagram）

#### 最佳提示词 - 序列图：

```
@mermAId 请为完整的订单处理过程生成一个Mermaid序列图，要求：
1. 从main函数开始到订单完成的完整流程
2. 显示所有对象之间的消息传递
3. 包含条件判断和循环
4. 显示异步操作（如通知发送）
5. 使用sequenceDiagram语法
```

![sequence](./images/sequence.png)

### 4. 生成组件图（Component Diagram）

#### 最佳提示词 - 架构组件图：

```
@mermAId 请根据代码结构生成一个Mermaid组件图，展示：
1. 系统的主要组件和模块
2. 组件之间的依赖关系
3. 接口和抽象层
4. 使用graph TD语法，用不同的形状表示不同类型的组件
```

![component](./images/component.png)

## 推荐的图表生成顺序

1. **首先生成类图** - 了解系统的静态结构
2. **然后生成主流程图** - 理解核心业务逻辑
3. **接着生成序列图** - 查看时间序列上的交互
4. **最后生成组件图** - 从架构角度理解系统

## 常用 Mermaid 语法参考

### 类图语法
```mermaid
classDiagram
    Class01 <|-- Class02 : 继承
    Class03 *-- Class04 : 组合
    Class05 o-- Class06 : 聚合
    Class07 .. Class08 : 依赖
    Class09 --> Class10 : 关联
```

### 流程图语法
```mermaid
flowchart TD
    A[开始] --> B{判断}
    B -->|是| C[处理]
    B -->|否| D[结束]
    C --> D
```

### 序列图语法
```mermaid
sequenceDiagram
    participant A as 对象A
    participant B as 对象B
    A->>B: 消息
    B-->>A: 返回
```

## 高级技巧

### 1. 分模块分析
对于复杂的代码，可以要求 Copilot 分模块生成图表：

```
@mermAId 请只为支付相关的类（PaymentProcessor及其子类）生成类图
```

### 2. 关注特定流程
可以要求生成特定场景的流程图：

```
@mermAId 请生成订单取消流程的详细流程图，包括库存释放和退款处理
```

### 3. 添加注释和说明
要求在图表中添加详细注释：

```
@mermAId 在生成的流程图中为每个关键步骤添加注释说明其业务含义
```
