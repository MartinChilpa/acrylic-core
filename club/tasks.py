from django.conf import settings
from django.apps import apps
from django.core.mail import send_mail
from acrylic.celery import app
import urllib.parse


@app.task(bind=True, max_retries=3)
def send_feedback_notification(self, feedback_id):
    Feedback = apps.get_model('club', 'Feedback')

    try:
        feedback = Feedback.objects.select_related('user', 'club').get(id=feedback_id)
    except Feedback.DoesNotExist:
        return False

    recipient = getattr(settings, 'FEEDBACK_NOTIFICATION_EMAIL', '')
    if not recipient:
        feedback.email_error = 'FEEDBACK_NOTIFICATION_EMAIL is not configured.'
        feedback.save(update_fields=['email_error', 'updated'])
        return False

    club_name = feedback.club.club_name if feedback.club else 'No club'
    subject = f'New Acrylic feedback - {club_name}'
    message = (
        'New feedback submitted from the Acrylic platform.\n\n'
        'CUSTOMER DETAILS\n'
        '----------------\n'
        f'Club: {club_name}\n'
        f'User ID: {feedback.user_id}\n'
        f'Email: {feedback.email}\n'
        f'Website: {feedback.website or "-"}\n'
        f'Submitted at: {feedback.submitted_at.isoformat()}\n\n'
        'MESSAGE\n'
        '-------\n'
        f'{feedback.message}\n\n'
        '---\n'
        f'Feedback ID: {feedback.uuid}\n'
    )

    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [recipient],
            fail_silently=False,
        )
        feedback.email_sent = True
        feedback.email_error = ''
        feedback.save(update_fields=['email_sent', 'email_error', 'updated'])
        return True
    except Exception as exc:
        feedback.email_sent = False
        feedback.email_error = str(exc)
        feedback.save(update_fields=['email_sent', 'email_error', 'updated'])
        raise self.retry(exc=exc, countdown=60)


def send_feedback_notification_sync(feedback_id):
    Feedback = apps.get_model('club', 'Feedback')

    try:
        feedback = Feedback.objects.select_related('user', 'club').get(id=feedback_id)
    except Feedback.DoesNotExist:
        return False

    recipient = getattr(settings, 'FEEDBACK_NOTIFICATION_EMAIL', '')
    if not recipient:
        feedback.email_error = 'FEEDBACK_NOTIFICATION_EMAIL is not configured.'
        feedback.save(update_fields=['email_error', 'updated'])
        return False

    club_name = feedback.club.club_name if feedback.club else 'No club'
    subject = f'New Acrylic feedback - {club_name}'
    message = (
        'New feedback submitted from the Acrylic platform.\n\n'
        'CUSTOMER DETAILS\n'
        '----------------\n'
        f'Club: {club_name}\n'
        f'User ID: {feedback.user_id}\n'
        f'Email: {feedback.email}\n'
        f'Website: {feedback.website or "-"}\n'
        f'Submitted at: {feedback.submitted_at.isoformat()}\n\n'
        'MESSAGE\n'
        '-------\n'
        f'{feedback.message}\n\n'
        '---\n'
        f'Feedback ID: {feedback.uuid}\n'
    )

    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [recipient],
            fail_silently=False,
        )
        feedback.email_sent = True
        feedback.email_error = ''
        feedback.save(update_fields=['email_sent', 'email_error', 'updated'])
        return True
    except Exception as exc:
        feedback.email_sent = False
        feedback.email_error = str(exc)
        feedback.save(update_fields=['email_sent', 'email_error', 'updated'])
        raise


def send_registration_invite(email):
    signup_url = f'{settings.FRONTEND_BASE_URL}auth/sign-up'
    email_string = urllib.parse.quote_plus(email)

    subject = f"Welcome to Acrylic"

    message = f"""
            Dear [Football Club / League / Athlete Name],

            Welcome to Acrylic:lizard:! We're thrilled to have you on board.

            Your account has been successfully set up and your personalized dashboard is ready to go. It's time to grow your audience with real music.

            Use the credentials below to get started:

                Access URL: 
                Email Address:
                Temporary Password:

            For security reasons, you will be prompted to change this password upon your first login.

            If you have any questions or need help getting started, reach out to your representative. We're here for you!


            """
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email], fail_silently=False)
