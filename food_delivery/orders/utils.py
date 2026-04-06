from io import BytesIO
from django.template.loader import get_template
from django.core.files.base import ContentFile
from django.core.mail import EmailMultiAlternatives
from xhtml2pdf import pisa


def generate_order_invoice(order):
    """
    Generates a PDF invoice for the given order and saves it to S3.
    """

    # 🔴 IMPORTANT: If already exists AND is S3 URL, return it
    if order.invoice_pdf and order.invoice_pdf.name:
        return order.invoice_pdf.url

    # 1. Render HTML Template
    template = get_template('orders/invoice_template.html')
    html = template.render({'order': order})

    # 2. Convert HTML to PDF
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("utf-8")), result)

    if not pdf.err:
        # 3. Create File Content
        filename = f"invoice_order_{order.id}.pdf"
        pdf_file = ContentFile(result.getvalue())

        print(f"DEBUG: Saving invoice to: {filename}")
        
        # 4. Save to model (which uploads to S3 if configured)
        order.invoice_pdf.save(
            filename,
            pdf_file,
            save=True
        )
        
        print(f"DEBUG: Saved URL: {order.invoice_pdf.url}")
        return order.invoice_pdf.url

    return None

def send_invoice_email(order):
    """
    Sends a professional PDF invoice email to the customer via AWS SES.
    """
    if not order.invoice_pdf:
        print(f"ERROR: Cannot send email for Order #{order.id} - No invoice PDF found.")
        return

    subject = f"Payment Successful - Your Order #{order.id} is Confirmed ✅"
    
    # Text version for simplicity
    text_content = f"""
Hi {order.user.username},

Your payment for Order #{order.id} has been successfully processed.
Your delicious meal is being prepared and will be delivered shortly!

Download your Invoice (S3): {order.invoice_pdf.url}

Thank you for choosing Foody 🚀
"""

    # Professional HTML version (directly in code for easy presentation!)
    html_content = f"""
<div style="font-family: Arial, sans-serif; max-width: 600px; margin: auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px;">
    <h1 style="color: #28a745; text-align: center;">Payment Successful ✅</h1>
    <p>Hi <strong>{order.user.username}</strong>,</p>
    <p>Your order has been confirmed and is being prepared by the restaurant.</p>
    <p style="background: #f8f9fa; padding: 15px; border-radius: 5px; font-weight: bold; text-align: center;">
        Your order is arriving shortly! 🛵💨
    </p>
    <div style="text-align: center; margin: 30px 0;">
        <a href="{order.invoice_pdf.url}" style="background: #007bff; color: white; padding: 12px 25px; text-decoration: none; border-radius: 5px; font-weight: bold;">
            Download PDF Invoice (S3)
        </a>
    </div>
    <hr style="border: 0; border-top: 1px solid #eee;">
    <p style="color: #666; font-size: 12px; text-align: center;">Thanks for choosing Foody 🚀</p>
</div>
"""

    try:
        from django.conf import settings
        print(f"DEBUG: Preparing to send SES email for Order #{order.id} from {settings.DEFAULT_FROM_EMAIL}...")
        email = EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[order.user.email],
        )
        email.attach_alternative(html_content, "text/html")
        email.send()
        print(f"SUCCESS: Professional invoice email sent for Order #{order.id} via SES! ✅")
    except Exception as e:
        print(f"ERROR: Failed to send SES email for Order #{order.id}: {e}")