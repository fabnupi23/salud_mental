from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Appointment


class AppointmentAccessTests(TestCase):
    """Verifica que cada usuario solo pueda ver y modificar sus propias citas."""

    def setUp(self):
        self.owner = User.objects.create_user('paciente', password='clave-segura-123')
        self.other = User.objects.create_user('intruso', password='clave-segura-123')
        self.professional = User.objects.create_user('psicologa', password='clave-segura-123')
        self.cita = Appointment.objects.create(
            user=self.owner,
            professional=self.professional,
            title='Primera sesión',
            date=timezone.now(),
        )

    def test_listado_requiere_autenticacion(self):
        response = self.client.get(reverse('citas'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/signin', response.url)

    def test_propietario_ve_su_cita(self):
        self.client.login(username='paciente', password='clave-segura-123')
        response = self.client.get(reverse('cita_detail', args=[self.cita.id]))
        self.assertEqual(response.status_code, 200)

    def test_otro_usuario_recibe_404_en_detalle(self):
        self.client.login(username='intruso', password='clave-segura-123')
        response = self.client.get(reverse('cita_detail', args=[self.cita.id]))
        self.assertEqual(response.status_code, 404)

    def test_otro_usuario_no_puede_eliminar(self):
        self.client.login(username='intruso', password='clave-segura-123')
        response = self.client.post(reverse('delete_task', args=[self.cita.id]))
        self.assertEqual(response.status_code, 404)
        self.assertTrue(Appointment.objects.filter(pk=self.cita.id).exists())

    def test_completar_y_eliminar_solo_por_post(self):
        self.client.login(username='paciente', password='clave-segura-123')
        self.assertEqual(self.client.get(reverse('complete_task', args=[self.cita.id])).status_code, 405)
        self.assertEqual(self.client.get(reverse('delete_task', args=[self.cita.id])).status_code, 405)

    def test_propietario_completa_su_cita(self):
        self.client.login(username='paciente', password='clave-segura-123')
        self.client.post(reverse('complete_task', args=[self.cita.id]))
        self.cita.refresh_from_db()
        self.assertIsNotNone(self.cita.datecompleted)

    def test_listado_no_muestra_citas_ajenas(self):
        self.client.login(username='intruso', password='clave-segura-123')
        response = self.client.get(reverse('citas'))
        self.assertNotContains(response, 'Primera sesión')
