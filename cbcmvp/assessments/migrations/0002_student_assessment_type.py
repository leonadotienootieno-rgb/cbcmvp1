from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('assessments', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='assessment_type',
            field=models.CharField(choices=[('CBC', 'CBC'), ('UNI', 'UNI')], default='CBC', max_length=3),
        ),
    ]
