"""
E-Commerce Order Processing System
Demonstrates complex class and method call relationships, suitable for generating Mermaid diagrams
"""
from typing import Dict, List, Optional
from dataclasses import dataclass
from enum import Enum
import logging
from datetime import datetime
from abc import ABC, abstractmethod


class OrderStatus(Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class PaymentStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"


@dataclass
class Product:
    id: str
    name: str
    price: float
    stock: int
    category: str


@dataclass
class Customer:
    id: str
    name: str
    email: str
    address: str
    membership_level: str


class PaymentProcessor(ABC):
    """Abstract payment processor"""
    
    @abstractmethod
    def process_payment(self, amount: float, payment_method: str) -> bool:
        pass
    
    @abstractmethod
    def refund_payment(self, transaction_id: str, amount: float) -> bool:
        pass


class CreditCardProcessor(PaymentProcessor):
    """Credit card payment processor"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.transaction_log: List[Dict] = []
    
    def process_payment(self, amount: float, payment_method: str) -> bool:
        """Process credit card payment"""
        try:
            # Simulate payment validation
            if self._validate_card(payment_method):
                transaction_id = self._generate_transaction_id()
                self._log_transaction(transaction_id, amount, "payment")
                return True
            return False
        except Exception as e:
            logging.error(f"Payment processing failed: {e}")
            return False
    
    def refund_payment(self, transaction_id: str, amount: float) -> bool:
        """Process refund"""
        if self._validate_transaction(transaction_id):
            self._log_transaction(transaction_id, amount, "refund")
            return True
        return False
    
    def _validate_card(self, card_number: str) -> bool:
        """Validate card number"""
        return len(card_number) >= 16
    
    def _generate_transaction_id(self) -> str:
        """Generate transaction ID"""
        return f"TXN_{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    def _log_transaction(self, transaction_id: str, amount: float, type: str):
        """Log transaction"""
        self.transaction_log.append({
            "transaction_id": transaction_id,
            "amount": amount,
            "type": type,
            "timestamp": datetime.now()
        })
    
    def _validate_transaction(self, transaction_id: str) -> bool:
        """Validate transaction ID"""
        return any(log["transaction_id"] == transaction_id for log in self.transaction_log)


class InventoryManager:
    """Inventory manager"""
    
    def __init__(self):
        self.products: Dict[str, Product] = {}
        self.reserved_stock: Dict[str, int] = {}
    
    def add_product(self, product: Product):
        """Add product"""
        self.products[product.id] = product
        self.reserved_stock[product.id] = 0
        logging.info(f"Product {product.name} added to inventory")
    
    def check_availability(self, product_id: str, quantity: int) -> bool:
        """Check inventory availability"""
        if product_id not in self.products:
            return False
        
        available = self.products[product_id].stock - self.reserved_stock.get(product_id, 0)
        return available >= quantity
    
    def reserve_stock(self, product_id: str, quantity: int) -> bool:
        """Reserve stock"""
        if self.check_availability(product_id, quantity):
            self.reserved_stock[product_id] = self.reserved_stock.get(product_id, 0) + quantity
            logging.info(f"Reserved {quantity} units of product {product_id}")
            return True
        return False
    
    def release_stock(self, product_id: str, quantity: int):
        """Release stock"""
        current_reserved = self.reserved_stock.get(product_id, 0)
        self.reserved_stock[product_id] = max(0, current_reserved - quantity)
        logging.info(f"Released {quantity} units of product {product_id}")
    
    def update_stock(self, product_id: str, quantity: int):
        """Update actual stock"""
        if product_id in self.products:
            self.products[product_id].stock -= quantity
            self.reserved_stock[product_id] = max(0, self.reserved_stock[product_id] - quantity)
            logging.info(f"Updated stock for product {product_id}, new stock: {self.products[product_id].stock}")


class NotificationService:
    """Notification service"""
    
    def __init__(self):
        self.email_provider = EmailProvider()
        self.sms_provider = SMSProvider()
    
    def send_order_confirmation(self, customer: Customer, order_id: str):
        """Send order confirmation notification"""
        self.email_provider.send_email(
            customer.email,
            "Order Confirmation",
            f"Your order {order_id} has been confirmed"
        )
        self._log_notification("order_confirmation", customer.id, order_id)
    
    def send_shipping_notification(self, customer: Customer, order_id: str, tracking_number: str):
        """Send shipping notification"""
        self.email_provider.send_email(
            customer.email,
            "Order Shipped",
            f"Your order {order_id} has been shipped. Tracking: {tracking_number}"
        )
        self.sms_provider.send_sms(
            customer.email,  # Assuming email field contains phone number
            f"Order {order_id} shipped. Track: {tracking_number}"
        )
        self._log_notification("shipping", customer.id, order_id)
    
    def send_delivery_confirmation(self, customer: Customer, order_id: str):
        """Send delivery confirmation notification"""
        self.email_provider.send_email(
            customer.email,
            "Order Delivered",
            f"Your order {order_id} has been delivered"
        )
        self._log_notification("delivery", customer.id, order_id)
    
    def _log_notification(self, type: str, customer_id: str, order_id: str):
        """Log notification"""
        logging.info(f"Notification sent - Type: {type}, Customer: {customer_id}, Order: {order_id}")


class EmailProvider:
    """Email service provider"""
    
    def send_email(self, to: str, subject: str, body: str) -> bool:
        """Send email"""
        # Simulate email sending
        logging.info(f"Email sent to {to}: {subject}")
        return True


class SMSProvider:
    """SMS service provider"""
    
    def send_sms(self, to: str, message: str) -> bool:
        """Send SMS"""
        # Simulate SMS sending
        logging.info(f"SMS sent to {to}: {message}")
        return True


class ShippingService:
    """Shipping service"""
    
    def __init__(self):
        self.shipping_providers = {
            "standard": StandardShipping(),
            "express": ExpressShipping(),
            "overnight": OvernightShipping()
        }
    
    def calculate_shipping_cost(self, weight: float, distance: float, method: str) -> float:
        """Calculate shipping cost"""
        provider = self.shipping_providers.get(method)
        if provider:
            return provider.calculate_cost(weight, distance)
        return 0.0
    
    def create_shipment(self, order_id: str, address: str, method: str) -> Optional[str]:
        """Create shipping order"""
        provider = self.shipping_providers.get(method)
        if provider:
            tracking_number = provider.create_shipment(order_id, address)
            logging.info(f"Shipment created for order {order_id}, tracking: {tracking_number}")
            return tracking_number
        return None
    
    def track_shipment(self, tracking_number: str) -> str:
        """Track shipping status"""
        # Simulate shipment tracking
        return "In Transit"


class StandardShipping:
    """Standard shipping"""
    
    def calculate_cost(self, weight: float, distance: float) -> float:
        return weight * 0.5 + distance * 0.1
    
    def create_shipment(self, order_id: str, address: str) -> str:
        return f"STD_{order_id}_{datetime.now().strftime('%Y%m%d')}"


class ExpressShipping:
    """Express shipping"""
    
    def calculate_cost(self, weight: float, distance: float) -> float:
        return weight * 0.8 + distance * 0.2
    
    def create_shipment(self, order_id: str, address: str) -> str:
        return f"EXP_{order_id}_{datetime.now().strftime('%Y%m%d')}"


class OvernightShipping:
    """Overnight shipping"""
    
    def calculate_cost(self, weight: float, distance: float) -> float:
        return weight * 1.5 + distance * 0.5
    
    def create_shipment(self, order_id: str, address: str) -> str:
        return f"ONT_{order_id}_{datetime.now().strftime('%Y%m%d')}"


class OrderItem:
    """Order item"""
    
    def __init__(self, product: Product, quantity: int):
        self.product = product
        self.quantity = quantity
        self.price_at_time = product.price
    
    def get_total_price(self) -> float:
        return self.price_at_time * self.quantity


class Order:
    """Order class"""
    
    def __init__(self, customer: Customer):
        self.id = self._generate_order_id()
        self.customer = customer
        self.items: List[OrderItem] = []
        self.status = OrderStatus.PENDING
        self.payment_status = PaymentStatus.PENDING
        self.created_at = datetime.now()
        self.shipping_address = customer.address
        self.tracking_number: Optional[str] = None
        self.total_amount = 0.0
        self.shipping_cost = 0.0
    
    def add_item(self, product: Product, quantity: int):
        """Add order item"""
        item = OrderItem(product, quantity)
        self.items.append(item)
        self._recalculate_total()
    
    def remove_item(self, product_id: str):
        """Remove order item"""
        self.items = [item for item in self.items if item.product.id != product_id]
        self._recalculate_total()
    
    def _generate_order_id(self) -> str:
        """Generate order ID"""
        return f"ORD_{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    def _recalculate_total(self):
        """Recalculate total amount"""
        self.total_amount = sum(item.get_total_price() for item in self.items)


class OrderProcessor:
    """Order processor - core business logic class"""
    
    def __init__(self):
        self.inventory_manager = InventoryManager()
        self.payment_processor = CreditCardProcessor("api_key_123")
        self.shipping_service = ShippingService()
        self.notification_service = NotificationService()
        self.order_validator = OrderValidator()
        self.discount_calculator = DiscountCalculator()
    
    def process_order(self, order: Order, payment_method: str, shipping_method: str = "standard") -> bool:
        """Main order processing workflow"""
        try:
            # 1. Validate order
            if not self.order_validator.validate_order(order):
                logging.error(f"Order validation failed for order {order.id}")
                return False
            
            # 2. Check inventory and reserve
            if not self._reserve_inventory(order):
                logging.error(f"Inventory reservation failed for order {order.id}")
                return False
            
            # 3. Calculate discount
            discount = self.discount_calculator.calculate_discount(order)
            order.total_amount = max(0, order.total_amount - discount)
            
            # 4. Calculate shipping cost
            shipping_cost = self._calculate_shipping(order, shipping_method)
            order.shipping_cost = shipping_cost
            order.total_amount += shipping_cost
            
            # 5. Process payment
            if not self._process_payment(order, payment_method):
                self._release_inventory(order)
                logging.error(f"Payment processing failed for order {order.id}")
                return False
            
            # 6. Update inventory
            self._update_inventory(order)
            
            # 7. Create shipping order
            tracking_number = self.shipping_service.create_shipment(
                order.id, order.shipping_address, shipping_method
            )
            order.tracking_number = tracking_number
            
            # 8. Update order status
            order.status = OrderStatus.PROCESSING
            order.payment_status = PaymentStatus.COMPLETED
            
            # 9. Send notifications
            self.notification_service.send_order_confirmation(order.customer, order.id)
            
            logging.info(f"Order {order.id} processed successfully")
            return True
            
        except Exception as e:
            logging.error(f"Order processing failed: {e}")
            self._handle_order_failure(order)
            return False
    
    def ship_order(self, order_id: str) -> bool:
        """Ship order"""
        # Simplified handling, should fetch order from database in practice
        logging.info(f"Shipping order {order_id}")
        # Send shipping notifications etc.
        return True
    
    def cancel_order(self, order: Order) -> bool:
        """Cancel order"""
        try:
            # 1. Release inventory
            self._release_inventory(order)
            
            # 2. Process refund
            if order.payment_status == PaymentStatus.COMPLETED:
                # Transaction ID needed here, simplified handling
                self.payment_processor.refund_payment("dummy_txn", order.total_amount)
                order.payment_status = PaymentStatus.REFUNDED
            
            # 3. Update status
            order.status = OrderStatus.CANCELLED
            
            logging.info(f"Order {order.id} cancelled successfully")
            return True
            
        except Exception as e:
            logging.error(f"Order cancellation failed: {e}")
            return False
    
    def _reserve_inventory(self, order: Order) -> bool:
        """Reserve inventory"""
        for item in order.items:
            if not self.inventory_manager.reserve_stock(item.product.id, item.quantity):
                # If any item reservation fails, release already reserved inventory
                self._release_inventory(order)
                return False
        return True
    
    def _release_inventory(self, order: Order):
        """Release inventory"""
        for item in order.items:
            self.inventory_manager.release_stock(item.product.id, item.quantity)
    
    def _update_inventory(self, order: Order):
        """Update inventory"""
        for item in order.items:
            self.inventory_manager.update_stock(item.product.id, item.quantity)
    
    def _calculate_shipping(self, order: Order, method: str) -> float:
        """Calculate shipping cost"""
        # Simplified calculation, should be based on product weight and delivery address
        total_weight = sum(item.quantity * 0.5 for item in order.items)  # Assuming 0.5kg per item
        distance = 100.0  # Assuming 100km distance
        return self.shipping_service.calculate_shipping_cost(total_weight, distance, method)
    
    def _process_payment(self, order: Order, payment_method: str) -> bool:
        """Process payment"""
        return self.payment_processor.process_payment(order.total_amount, payment_method)
    
    def _handle_order_failure(self, order: Order):
        """Handle order failure"""
        self._release_inventory(order)
        order.status = OrderStatus.CANCELLED
        logging.error(f"Order {order.id} failed and has been cancelled")


class OrderValidator:
    """Order validator"""
    
    def validate_order(self, order: Order) -> bool:
        """Validate order"""
        if not order.items:
            logging.error("Order has no items")
            return False
        
        if not order.customer:
            logging.error("Order has no customer")
            return False
        
        if not self._validate_customer(order.customer):
            return False
        
        return True
    
    def _validate_customer(self, customer: Customer) -> bool:
        """Validate customer information"""
        if not customer.email or "@" not in customer.email:
            logging.error("Invalid customer email")
            return False
        
        if not customer.address:
            logging.error("Customer address is required")
            return False
        
        return True


class DiscountCalculator:
    """Discount calculator"""
    
    def calculate_discount(self, order: Order) -> float:
        """Calculate discount"""
        total_discount = 0.0
        
        # Member discount
        member_discount = self._calculate_membership_discount(order)
        total_discount += member_discount
        
        # Bulk purchase discount
        bulk_discount = self._calculate_bulk_discount(order)
        total_discount += bulk_discount
        
        # First-time purchase discount
        first_time_discount = self._calculate_first_time_discount(order)
        total_discount += first_time_discount
        
        logging.info(f"Total discount for order {order.id}: ${total_discount:.2f}")
        return total_discount
    
    def _calculate_membership_discount(self, order: Order) -> float:
        """Calculate membership discount"""
        membership_discounts = {
            "bronze": 0.05,
            "silver": 0.10,
            "gold": 0.15,
            "platinum": 0.20
        }
        
        discount_rate = membership_discounts.get(order.customer.membership_level, 0)
        return order.total_amount * discount_rate
    
    def _calculate_bulk_discount(self, order: Order) -> float:
        """Calculate bulk purchase discount"""
        total_items = sum(item.quantity for item in order.items)
        
        if total_items >= 10:
            return order.total_amount * 0.1
        elif total_items >= 5:
            return order.total_amount * 0.05
        
        return 0.0
    
    def _calculate_first_time_discount(self, order: Order) -> float:
        """Calculate first-time purchase discount"""
        # Simplified handling, assuming all customers are first-time purchasers
        if order.customer.membership_level == "new":
            return min(order.total_amount * 0.1, 50.0)  # Maximum $50 discount
        
        return 0.0


def main():
    """Main function - demonstrates complete order processing workflow"""
    # Setup logging
    logging.basicConfig(level=logging.INFO, 
                       format='%(asctime)s - %(levelname)s - %(message)s')
    
    # Initialize system
    processor = OrderProcessor()
    
    # Add products to inventory
    products = [
        Product("P001", "Laptop", 999.99, 50, "Electronics"),
        Product("P002", "Mouse", 29.99, 100, "Electronics"),
        Product("P003", "Keyboard", 79.99, 75, "Electronics"),
        Product("P004", "Monitor", 299.99, 30, "Electronics"),
    ]
    
    for product in products:
        processor.inventory_manager.add_product(product)
    
    # Create customer
    customer = Customer("C001", "John Doe", "john@example.com", 
                       "123 Main St, City, State", "gold")
    
    # Create order
    order = Order(customer)
    order.add_item(products[0], 1)  # 1 laptop
    order.add_item(products[1], 2)  # 2 mice
    order.add_item(products[2], 1)  # 1 keyboard
    
    # Process order
    success = processor.process_order(order, "4111111111111111", "express")
    
    if success:
        print(f"Order {order.id} processed successfully!")
        print(f"Total amount: ${order.total_amount:.2f}")
        print(f"Tracking number: {order.tracking_number}")
        
        # Simulate shipping
        processor.ship_order(order.id)
        processor.notification_service.send_shipping_notification(
            customer, order.id, order.tracking_number
        )
    else:
        print(f"Order {order.id} processing failed!")


if __name__ == "__main__":
    main()