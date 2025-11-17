from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
import requests
from datetime import timedelta
import json
from urllib.parse import quote
from dotenv import load_dotenv
import os
from app.core.auth import create_access_token, get_current_active_user

load_dotenv()
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
GOOGLE_REDIRECT_URI = os.getenv("GOOGLE_REDIRECT_URI")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

from app.models.models import Subscriptionreminder, User
from app.models.schemas import (
    Token, 
    UserOut, 
    SubscriptionreminderCreate, 
    SubscriptionreminderUpdate, 
    SubscriptionreminderOut
)


router = APIRouter(prefix="/users", tags=["Users"])


# Request model for Google auth
class GoogleAuthRequest(BaseModel):
    code: str


@router.get("/login/google")
async def login_google():
    """
    Step 1: Redirect user to Google OAuth login page
    Returns the Google OAuth authorization URL
    """
    google_auth_url = (
        f"https://accounts.google.com/o/oauth2/auth?"
        f"response_type=code&"
        f"client_id={GOOGLE_CLIENT_ID}&"
        f"redirect_uri={GOOGLE_REDIRECT_URI}&"
        f"scope=openid%20profile%20email&"
        f"access_type=offline"
    )
    
    return {
        "url": google_auth_url,
        "message": "Redirect user to this URL for Google authentication"
    }


@router.get("/callback")
async def google_callback(code: str):
    """
    Step 2: Google OAuth callback endpoint (with RedirectResponse)
    - Google redirects here with authorization code
    - Exchanges code for access token with Google
    - Creates/updates user in database
    - Generates JWT token
    - Redirects browser to frontend callback page with token data
    - Frontend handles token storage and final dashboard redirect
    """
    
    print(f"=== Google Callback Called ===")
    print(f"Received code: {code[:20] if code else 'None'}...")
    
    if not code:
        return RedirectResponse(
            url="http://localhost:5500/frontend/callback.html?error=no_code",
            status_code=302
        )
    
    try:
        # Exchange authorization code for access token
        token_url = "https://oauth2.googleapis.com/token"
        
        data = {
            "code": code,
            "client_id": GOOGLE_CLIENT_ID,
            "client_secret": GOOGLE_CLIENT_SECRET,
            "redirect_uri": GOOGLE_REDIRECT_URI,
            "grant_type": "authorization_code",
        }
        
        print(f"Exchanging code for token...")
        token_response = requests.post(token_url, data=data)
        token_response.raise_for_status()
        tokens = token_response.json()
        
        access_token = tokens.get("access_token")
        
        if not access_token:
            return RedirectResponse(
                url="http://localhost:5500/frontend/callback.html?error=no_access_token",
                status_code=302
            )
        
        # Get user info from Google
        print(f"Getting user info from Google...")
        user_info_response = requests.get(
            "https://www.googleapis.com/oauth2/v2/userinfo",
            headers={"Authorization": f"Bearer {access_token}"}
        )
        user_info_response.raise_for_status()
        user_info = user_info_response.json()
        
        # Extract user information
        google_id = user_info.get("id")
        email = user_info.get("email")
        name = user_info.get("name", "")
        picture = user_info.get("picture")
        
        print(f"User info received: email={email}, google_id={google_id}")
        
        if not google_id or not email:
            return RedirectResponse(
                url="http://localhost:5500/frontend/callback.html?error=incomplete_user_info",
                status_code=302
            )
        
        # Check if user exists in database (Tortoise ORM)
        print(f"Checking if user exists in database...")
        user = await User.get_or_none(email=email)
        
        if user:
            # Update existing user
            print(f"Updating existing user: {email}")
            user.google_id = google_id
            user.name = name
            user.picture = picture
            user.is_active = True
            await user.save()
        else:
            # Create new user
            print(f"Creating new user: {email}")
            user = await User.create(
                email=email,
                name=name,
                google_id=google_id,
                picture=picture,
                is_active=True
            )
        
        print(f"User saved successfully: id={user.id}, email={user.email}")
        
        # Generate JWT token for the user
        print(f"Generating JWT token...")
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        jwt_token = create_access_token(
            data={"sub": user.email, "user_id": user.id},
            expires_delta=access_token_expires
        )
        
        print(f"Authentication successful for user: {user.email}")
        
        # Prepare token data for frontend
        token_data = {
            "access_token": jwt_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "email": user.email,
                "name": user.name,
                "picture": user.picture,
                "google_id": user.google_id,
                "is_active": user.is_active,
                "created_at": user.created_at.isoformat(),
                "updated_at": user.updated_at.isoformat()
            }
        }
        
        # Encode token data for URL parameter
        token_data_encoded = quote(json.dumps(token_data))
        
        # Redirect to frontend callback page with token data
        frontend_url = f"http://localhost:5500/frontend/callback.html?token_data={token_data_encoded}"
        
        print(f"Redirecting to frontend: {frontend_url[:150]}...")
        print(f"Token data keys: {list(token_data.keys())}")
        return RedirectResponse(url=frontend_url, status_code=302)
        
    except requests.exceptions.RequestException as e:
        print(f"Error during Google API call: {str(e)}")
        return RedirectResponse(
            url="http://localhost:5500/frontend/callback.html?error=google_api_error",
            status_code=302
        )
    except Exception as e:
        print(f"Error during authentication: {str(e)}")
        import traceback
        traceback.print_exc()
        return RedirectResponse(
            url="http://localhost:5500/frontend/callback.html?error=authentication_failed",
            status_code=302
        )


@router.post("/auth/google")
async def google_auth(request: GoogleAuthRequest):
    """
    Clean Google OAuth endpoint - Pure JSON API
    - No redirects
    - No frontend URLs
    - Pure backend logic
    - Works for web, mobile, any client
    
    Frontend sends code, backend returns JWT + user data
    """
    try:
        # Exchange code for access token
        token_response = requests.post(
            "https://oauth2.googleapis.com/token",
            data={
                "code": request.code,
                "client_id": GOOGLE_CLIENT_ID,
                "client_secret": GOOGLE_CLIENT_SECRET,
                "redirect_uri": "http://localhost:5500/frontend/callback.html",  # Must match frontend
                "grant_type": "authorization_code",
            },
        )
        
        if not token_response.ok:
            return {"error": "token_exchange_failed", "details": token_response.text}
        
        tokens = token_response.json()
        access_token = tokens.get("access_token")
        
        if not access_token:
            return {"error": "no_access_token"}
        
        # Get user info from Google
        userinfo_response = requests.get(
            "https://www.googleapis.com/oauth2/v2/userinfo",
            headers={"Authorization": f"Bearer {access_token}"}
        )
        
        if not userinfo_response.ok:
            return {"error": "failed_to_get_user_info"}
        
        userinfo = userinfo_response.json()
        
        email = userinfo.get("email")
        google_id = userinfo.get("id")
        name = userinfo.get("name", "")
        picture = userinfo.get("picture")
        
        if not email or not google_id:
            return {"error": "incomplete_user_info"}
        
        # Create or update user in database
        user = await User.get_or_none(email=email)
        
        if user:
            # Update existing user
            user.google_id = google_id
            user.name = name
            user.picture = picture
            user.is_active = True
            await user.save()
        else:
            # Create new user
            user = await User.create(
                email=email,
                name=name,
                google_id=google_id,
                picture=picture,
                is_active=True
            )
        
        # Generate JWT token
        jwt_token = create_access_token(
            data={"sub": user.email, "user_id": user.id},
            expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        )
        
        # Return clean JSON response
        return {
            "access_token": jwt_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "email": user.email,
                "name": user.name,
                "picture": user.picture,
                "google_id": user.google_id,
                "is_active": user.is_active
            }
        }
        
    except Exception as e:
        print(f"Error during authentication: {str(e)}")
        import traceback
        traceback.print_exc()
        return {"error": str(e)}


@router.get("/me", response_model=UserOut)
async def get_current_user_info(current_user: User = Depends(get_current_active_user)):
    """
    Protected endpoint: Get current authenticated user information
    Requires valid JWT token in Authorization header: Bearer <token>
    """
    return UserOut.model_validate(current_user)


@router.get("/protected-example")
async def protected_route_example(current_user: User = Depends(get_current_active_user)):
    """
    Example of a protected endpoint that requires JWT authentication
    Use this pattern for all your protected API endpoints
    
    To access this endpoint:
    1. First authenticate via Google OAuth (/users/login/google and /users/callback)
    2. Get the JWT token from the response
    3. Include it in the Authorization header: Bearer <your_jwt_token>
    """
    return {
        "message": f"Hello {current_user.name}! This is a protected endpoint.",
        "user_email": current_user.email,
        "user_id": current_user.id,
        "access_granted": True
    }


subscription_router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@subscription_router.post("/", response_model=SubscriptionreminderOut, status_code=status.HTTP_201_CREATED)
async def create_subscription(
    subscription: SubscriptionreminderCreate,
    current_user: User = Depends(get_current_active_user)
):
    """
    Create a new subscription reminder for the authenticated user.
    
    Required fields:
    - type: Subscription type (e.g., NETFLIX, AMAZON_PRIME, etc.)
    - subscription_name: Name of the subscription
    - subscription_amount: Amount paid for subscription
    - subscription_start_date: Start date of subscription
    - subscription_end_date: End date of subscription
    - subscription_reminder_before_days: Days before expiry to send reminder
    """
    try:
        # Create subscription with the authenticated user object (not just ID)
        subscription_data = subscription.model_dump()
        subscription_data['user_id'] = current_user  # ✅ Pass the User object, not the ID
        
        new_subscription = await Subscriptionreminder.create(**subscription_data)
        
        # Convert to dict with proper user_id
        sub_dict = {
            'id': new_subscription.id,
            'type': new_subscription.type,
            'user_id': new_subscription.user_id_id,
            'subscription_name': new_subscription.subscription_name,
            'subscription_amount': new_subscription.subscription_amount,
            'subscription_start_date': new_subscription.subscription_start_date,
            'subscription_end_date': new_subscription.subscription_end_date,
            'subscription_reminder_before_days': new_subscription.subscription_reminder_before_days,
            'created_at': new_subscription.created_at,
            'is_active': new_subscription.is_active,
            'is_whatsapp_reminder': new_subscription.is_whatsapp_reminder,
            'is_email_reminder': new_subscription.is_email_reminder
        }
        
        return SubscriptionreminderOut.model_validate(sub_dict)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create subscription: {str(e)}"
        )


@subscription_router.get("/", response_model=list[SubscriptionreminderOut])
async def list_subscriptions(
    skip: int = 0,
    limit: int = 100,
    is_active: bool | None = None,
    current_user: User = Depends(get_current_active_user)
):
    """
    List all subscription reminders for the authenticated user.
    
    Optional query parameters:
    - skip: Number of records to skip (default: 0)
    - limit: Maximum number of records to return (default: 100)
    - is_active: Filter by active status (optional)
    """
    query = Subscriptionreminder.filter(user_id=current_user.id)
    
    if is_active is not None:
        query = query.filter(is_active=is_active)
    
    subscriptions = await query.offset(skip).limit(limit).all()
    
    # Convert to dict and manually set user_id as integer
    result = []
    for sub in subscriptions:
        sub_dict = {
            'id': sub.id,
            'type': sub.type,
            'user_id': sub.user_id_id,  # Access the actual foreign key ID field
            'subscription_name': sub.subscription_name,
            'subscription_amount': sub.subscription_amount,
            'subscription_start_date': sub.subscription_start_date,
            'subscription_end_date': sub.subscription_end_date,
            'subscription_reminder_before_days': sub.subscription_reminder_before_days,
            'created_at': sub.created_at,
            'is_active': sub.is_active,
            'is_whatsapp_reminder': sub.is_whatsapp_reminder,
            'is_email_reminder': sub.is_email_reminder
        }
        result.append(SubscriptionreminderOut.model_validate(sub_dict))
    
    return result


@subscription_router.get("/{subscription_id}", response_model=SubscriptionreminderOut)
async def get_subscription(
    subscription_id: int,
    current_user: User = Depends(get_current_active_user)
):
    """
    Get a specific subscription reminder by ID.
    
    Returns 404 if subscription doesn't exist or doesn't belong to the authenticated user.
    """
    subscription = await Subscriptionreminder.get_or_none(
        id=subscription_id,
        user_id=current_user.id
    )
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )
    
    # Convert to dict with proper user_id
    sub_dict = {
        'id': subscription.id,
        'type': subscription.type,
        'user_id': subscription.user_id_id,  # Access the actual foreign key ID field
        'subscription_name': subscription.subscription_name,
        'subscription_amount': subscription.subscription_amount,
        'subscription_start_date': subscription.subscription_start_date,
        'subscription_end_date': subscription.subscription_end_date,
        'subscription_reminder_before_days': subscription.subscription_reminder_before_days,
        'created_at': subscription.created_at,
        'is_active': subscription.is_active,
        'is_whatsapp_reminder': subscription.is_whatsapp_reminder,
        'is_email_reminder': subscription.is_email_reminder
    }
    
    return SubscriptionreminderOut.model_validate(sub_dict)


@subscription_router.put("/{subscription_id}", response_model=SubscriptionreminderOut)
async def update_subscription(
    subscription_id: int,
    subscription_update: SubscriptionreminderUpdate,
    current_user: User = Depends(get_current_active_user)
):
    """
    Update a subscription reminder.
    
    Only updates fields that are provided in the request.
    Returns 404 if subscription doesn't exist or doesn't belong to the authenticated user.
    """
    subscription = await Subscriptionreminder.get_or_none(
        id=subscription_id,
        user_id=current_user.id
    )
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )
    
    # Update only provided fields
    update_data = subscription_update.model_dump(exclude_unset=True)
    
    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields to update"
        )
    
    for field, value in update_data.items():
        setattr(subscription, field, value)
    
    await subscription.save()
    
    # Convert to dict with proper user_id
    sub_dict = {
        'id': subscription.id,
        'type': subscription.type,
        'user_id': subscription.user_id_id,
        'subscription_name': subscription.subscription_name,
        'subscription_amount': subscription.subscription_amount,
        'subscription_start_date': subscription.subscription_start_date,
        'subscription_end_date': subscription.subscription_end_date,
        'subscription_reminder_before_days': subscription.subscription_reminder_before_days,
        'created_at': subscription.created_at,
        'is_active': subscription.is_active,
        'is_whatsapp_reminder': subscription.is_whatsapp_reminder,
        'is_email_reminder': subscription.is_email_reminder
    }
    
    return SubscriptionreminderOut.model_validate(sub_dict)


@subscription_router.patch("/{subscription_id}/toggle-active", response_model=SubscriptionreminderOut)
async def toggle_subscription_active(
    subscription_id: int,
    current_user: User = Depends(get_current_active_user)
):
    """
    Toggle the active status of a subscription reminder.
    
    Returns 404 if subscription doesn't exist or doesn't belong to the authenticated user.
    """
    subscription = await Subscriptionreminder.get_or_none(
        id=subscription_id,
        user_id=current_user.id
    )
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )
    
    subscription.is_active = not subscription.is_active
    await subscription.save()
    
    # Convert to dict with proper user_id
    sub_dict = {
        'id': subscription.id,
        'type': subscription.type,
        'user_id': subscription.user_id_id,
        'subscription_name': subscription.subscription_name,
        'subscription_amount': subscription.subscription_amount,
        'subscription_start_date': subscription.subscription_start_date,
        'subscription_end_date': subscription.subscription_end_date,
        'subscription_reminder_before_days': subscription.subscription_reminder_before_days,
        'created_at': subscription.created_at,
        'is_active': subscription.is_active,
        'is_whatsapp_reminder': subscription.is_whatsapp_reminder,
        'is_email_reminder': subscription.is_email_reminder
    }
    
    return SubscriptionreminderOut.model_validate(sub_dict)


@subscription_router.delete("/{subscription_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_subscription(
    subscription_id: int,
    current_user: User = Depends(get_current_active_user)
):
    """
    Delete a subscription reminder.
    
    Returns 404 if subscription doesn't exist or doesn't belong to the authenticated user.
    """
    subscription = await Subscriptionreminder.get_or_none(
        id=subscription_id,
        user_id=current_user.id
    )
    
    if not subscription:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Subscription not found"
        )
    
    await subscription.delete()
    return None