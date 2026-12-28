from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("notifications", "0001_initial")]
    operations = [
        migrations.AddField(
            model_name="alertpreference",
            name="telegram_link_expires_at",
            field=models.DateTimeField(blank=True, null=True),
        )
    ]
