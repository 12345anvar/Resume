from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)
    title_ru = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    description_ru = models.TextField(blank=True)
    technologies = models.CharField(max_length=200)
    technologies_ru = models.CharField(max_length=200, blank=True)
    github_link = models.URLField()
    demo_link = models.URLField(blank=True, null=True)
    image = models.ImageField(upload_to='projects/')
    image_ru = models.ImageField(upload_to='projects/', blank=True, null=True)

    def localized_title(self, lang='en'):
        if lang == 'ru' and self.title_ru:
            return self.title_ru
        return self.title

    def localized_description(self, lang='en'):
        if lang == 'ru' and self.description_ru:
            return self.description_ru
        return self.description

    def localized_technologies(self, lang='en'):
        if lang == 'ru' and self.technologies_ru:
            return self.technologies_ru
        return self.technologies

    def localized_image(self, lang='en'):
        if lang == 'ru' and self.image_ru:
            return self.image_ru
        return self.image

    def __str__(self):
        return self.title
