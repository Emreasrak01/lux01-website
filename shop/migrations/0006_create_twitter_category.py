from django.db import migrations


def create_twitter_category(apps, schema_editor):
    Category = apps.get_model("shop", "Category")
    Category.objects.get_or_create(
        slug="twitter",
        defaults={
            "name": "Twitter",
            "icon_class": "bi-twitter-x",
        },
    )


def remove_twitter_category(apps, schema_editor):
    Category = apps.get_model("shop", "Category")
    Category.objects.filter(slug="twitter").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("shop", "0005_slider_is_active_help"),
    ]

    operations = [
        migrations.RunPython(create_twitter_category, remove_twitter_category),
    ]
