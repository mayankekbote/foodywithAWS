from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from accounts.decorators import role_required
from orders.models import Order
from .models import Payment


@role_required(['customer'])
def select_payment_method(request, order_id):
    """Select payment method for an order"""
    order = get_object_or_404(Order, id=order_id, user=request.user, status='placed')
    
    # Check if payment already exists
    payment = Payment.objects.filter(order=order).first()
    if payment and payment.status == 'success':
        return redirect('payment_success', payment_id=payment.id)
    
    return render(request, 'payments/select_payment_method.html', {
        'order': order,
        'methods': ['cod', 'upi', 'card']
    })


@role_required(['customer'])
def process_payment(request, order_id):
    """Process payment for an order"""
    if request.method != 'POST':
        return redirect('order_detail', order_id=order_id)
    
    order = get_object_or_404(Order, id=order_id, user=request.user)
    method = request.POST.get('payment_method', 'cod')
    
    if method not in ['cod', 'upi', 'card']:
        messages.error(request, 'Invalid payment method.')
        return redirect('select_payment_method', order_id=order_id)
    
    # Delete existing pending payments
    Payment.objects.filter(order=order, status='pending').delete()
    
    # Create payment
    payment = Payment.objects.create(
        order=order,
        amount=order.total_amount,
        method=method,
        status='pending'
    )
    
    # Different handling for different payment methods
    if method == 'cod':
        # Cash on delivery - auto approve
        payment.status = 'success'
        payment.save()
        order.status = 'accepted'
        order.save()
        messages.success(request, 'Order confirmed with Cash on Delivery.')
        return redirect('payment_success', payment_id=payment.id)
    
    elif method == 'upi':
        return redirect('upi_payment', payment_id=payment.id)
    
    elif method == 'card':
        return redirect('card_payment', payment_id=payment.id)
    
    return redirect('order_detail', order_id=order_id)


@role_required(['customer'])
def upi_payment(request, payment_id):
    """UPI Payment Gateway"""
    payment = get_object_or_404(Payment, id=payment_id)
    
    if payment.order.user != request.user:
        messages.error(request, 'Unauthorized access.')
        return redirect('order_history')
    
    if request.method == 'POST':
        # Simulate UPI payment processing
        upi_id = request.POST.get('upi_id', '')
        
        if not upi_id or '@' not in upi_id:
            messages.error(request, 'Invalid UPI ID.')
            return render(request, 'payments/upi_payment.html', {'payment': payment})
        
        # In production, integrate with actual UPI gateway
        # For now, we'll approve the payment
        payment.status = 'success'
        payment.save()
        payment.order.status = 'accepted'
        payment.order.save()
        messages.success(request, 'Payment successful!')
        
        return redirect('payment_success', payment_id=payment.id)
    
    return render(request, 'payments/upi_payment.html', {'payment': payment})


@role_required(['customer'])
def card_payment(request, payment_id):
    """Card Payment Gateway"""
    payment = get_object_or_404(Payment, id=payment_id)
    
    if payment.order.user != request.user:
        messages.error(request, 'Unauthorized access.')
        return redirect('order_history')
    
    if request.method == 'POST':
        # Validate card details
        card_number = request.POST.get('card_number', '').replace(' ', '')
        cvv = request.POST.get('cvv', '')
        card_holder = request.POST.get('card_holder', '')
        
        if not card_number or len(card_number) != 16:
            messages.error(request, 'Invalid card number.')
            return render(request, 'payments/card_payment.html', {'payment': payment})
        
        if not cvv or len(cvv) != 3:
            messages.error(request, 'Invalid CVV.')
            return render(request, 'payments/card_payment.html', {'payment': payment})
        
        if not card_holder:
            messages.error(request, 'Card holder name is required.')
            return render(request, 'payments/card_payment.html', {'payment': payment})
        
        # In production, integrate with actual payment gateway
        # For now, we'll approve the payment
        payment.status = 'success'
        payment.save()
        payment.order.status = 'accepted'
        payment.order.save()
        messages.success(request, 'Payment successful!')
        
        return redirect('payment_success', payment_id=payment.id)
    
    return render(request, 'payments/card_payment.html', {'payment': payment})


@role_required(['customer'])
def payment_success(request, payment_id):
    """Payment success page - Triggers Invoice Generation & SES Email"""
    payment = get_object_or_404(Payment, id=payment_id)
    
    if payment.order.user != request.user:
        messages.error(request, 'Unauthorized access.')
        return redirect('order_history')
    
    # --- AWS CLOUD INTEGRATION: Generate & Send Professional Invoice ---
    from orders.utils import generate_order_invoice, send_invoice_email
    
    # 1. Generate Invoice (Auto-uploads to S3)
    invoice_url = generate_order_invoice(payment.order)
    
    # 2. Send Professional Email (via AWS SES)
    send_invoice_email(payment.order)
    
    return render(request, 'payments/payment_success.html', {
        'payment': payment, 
        'order': payment.order,
        'invoice_url': invoice_url
    })


@role_required(['customer'])
def payment_failed(request, payment_id):
    """Payment failed page"""
    payment = get_object_or_404(Payment, id=payment_id)
    
    if payment.order.user != request.user:
        messages.error(request, 'Unauthorized access.')
        return redirect('order_history')
    
    payment.status = 'failed'
    payment.save()
    
    return render(request, 'payments/payment_failed.html', {'payment': payment, 'order': payment.order})

