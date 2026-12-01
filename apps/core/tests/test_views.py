
from django.test import TestCase
from django.urls import reverse


class SobrePageViewTest(TestCase):
    def test_sobre_page_renders(self):
        response = self.client.get(reverse('core:sobre'))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'website/sobre.html')
        self.assertContains(response, 'Sobre')
        self.assertContains(response, '<title>Sobre - Repositório TCCEs</title>')
        self.assertContains(response, 'Ficha técnica')
        self.assertContains(response, 'Revisão e curadoria')
        self.assertContains(response, 'Comitê Gestor')
        self.assertContains(response, 'Mariane Ribeiro - Cargo')
        self.assertContains(response, 'Letícia Lima (IABS)')
        self.assertContains(response, 'João Pedro Alves Loiola')
        self.assertContains(response, 'Pedro Henrique Soares')
        self.assertContains(response, 'Pedro Costa')
        self.assertContains(response, 'João Pedro Peixoto')
        technical_sheet_section_end = response.content.index(
            b'</section>', response.content.index(b'id="ficha-tecnica-title"')
        )
        contact_form_section = response.content.index(b'<!-- Contact Form Section -->')
        self.assertLess(technical_sheet_section_end, contact_form_section)
        self.assertLess(
            response.content.index('João Pedro Peixoto'.encode()),
            response.content.index(b'name="nome"'),
        )

    def test_sobre_url_resolves_to_sobre_path(self):
        self.assertEqual(reverse('core:sobre'), '/sobre/')
