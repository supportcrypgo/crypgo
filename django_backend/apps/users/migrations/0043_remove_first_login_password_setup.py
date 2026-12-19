from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("users", "0042_customuser_password_setup_required_and_more"),
    ]

    operations = [
        migrations.DeleteModel(
            name="FirstLoginPasswordSetupChallenge",
        ),
        migrations.RemoveField(
            model_name="customuser",
            name="password_setup_required",
        ),
    ]