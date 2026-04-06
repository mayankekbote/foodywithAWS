from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,get_user_model,logout
from django.contrib import messages
from django.http import HttpResponse
from django.utils import timezone
from .forms import SignUpForm,AddressForm
from .utils import send_otp_email
from .decorators import role_required
from .models import EmailOTP,User,Address
# Create your views here.

def login_view(request):
    if request.method == "POST":
       username = request.POST.get('username')
       password = request.POST.get('password')

       user = authenticate(request,username=username,password=password)

       if not user:
           return render(request,'accounts/login.html',{'error':'Invalid Credentials'})
       
       if not user.is_active:
           return render(request,'accounts/login.html',{'error':'Verify Your Email First'})
       
       login(request,user)

       if user.role == 'customer':
            return redirect('customer_dashboard')
       elif user.role == 'owner':
            return redirect('owner_dashboard')
       elif user.role == 'admin':
            return redirect('admin_dashboard')


       return render(request,'core/home.html')
       
    return render(request,'accounts/login.html')



def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.is_active = True  # ✅ Auto-activate user (Removed OTP requirement)
            user.save()

            messages.success(request, "Registration successful! You can now log in.")
            return redirect('login')
    else:
        form = SignUpForm()

    return render(request,'accounts/signup.html',{'form' : form})




# OTP Verification
def verify_otp_view(request):
    user_id =  request.session.get('verify_user_id')

    if not user_id:
        return HttpResponse("Session Experied")
    
    if request.method == "POST":
        otp_entered = request.POST.get('otp')

        try:
            otp_obj = EmailOTP.objects.filter(
                user_id = user_id,
                otp = otp_entered,
                is_used = False
            ).latest('created_at')
        except EmailOTP.DoesNotExist:
            return render(request,'accounts/verify_otp.html', {'error' : 'Invalid OTP'})
    
        if otp_obj.is_expired():
            return render(request,'accounts/verify_otp.html', {'error' : 'OTP Expired'})
        
        user = otp_obj.user
        user.is_active = True
        user.save()

        otp_obj.is_used = True
        otp_obj.save()

        return render(request,'core/customer_dashboard.html')
        
    return render(request,'accounts/verify_otp.html')




def resend_otp_view(request):
    user_id = request.session.get('verify_user_id')

    if not user_id:
        return HttpResponse("Session Expired")
    
    user = User.objects.get(id = user_id)

    if user.is_active:
        return HttpResponse("Already Verified")
    
    send_otp_email(user)
    return redirect('verify_otp')


def logout_view(request):
    logout(request)
    return redirect('login')


@role_required(['customer'])
def add_address(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            address = form.save(commit=False)
            address.user = request.user
            address.save()
            return redirect('manage_addresses')
    else:
        form = AddressForm()

    return render(request, 'accounts/add_address.html', {'form': form})


@role_required(['customer'])
def manage_addresses(request):
    addresses = Address.objects.filter(user=request.user)
    return render(request, 'accounts/manage_addresses.html', {
        'addresses': addresses
    })


@role_required(['customer'])
def delete_address(request, address_id):
    """Delete an address"""
    address = get_object_or_404(Address, id=address_id, user=request.user)
    
    if request.method == 'POST':
        address.delete()
        return redirect('manage_addresses')
    
    return render(request, 'accounts/confirm_delete_address.html', {'address': address})


@role_required(['customer'])
def edit_address(request, address_id):
    """Edit an existing address"""
    address = get_object_or_404(Address, id=address_id, user=request.user)
    
    if request.method == 'POST':
        form = AddressForm(request.POST, instance=address)
        if form.is_valid():
            form.save()
            return redirect('manage_addresses')
    else:
        form = AddressForm(instance=address)

    return render(request, 'accounts/add_address.html', {'form': form, 'is_edit': True})