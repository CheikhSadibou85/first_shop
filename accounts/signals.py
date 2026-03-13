from allauth.socialaccount.signals import pre_social_login
from django.dispatch import receiver

@receiver(pre_social_login)
def link_to_local_user(sender, request, sociallogin, **kwargs):
    email = sociallogin.account.extra_data.get('email')
    if email:
        from django.contrib.auth import get_user_model
        User = get_user_model()
        users = User.objects.filter(email=email)
        if users:
            sociallogin.connect(request, users[0])
            