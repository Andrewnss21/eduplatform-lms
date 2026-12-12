"""
Serializadores DRF para la aplicación 'users'.

Transforman las instancias de User y PerfilUsuario a formato JSON
y aplican validaciones de seguridad como el cifrado de contraseñas.
"""

from django.contrib.auth.models import User
from rest_framework import serializers

from .models import PerfilUsuario


class UsuarioSerializer(serializers.ModelSerializer):
    """
    Serializador para la gestión CRUD de usuarios del sistema.
    Protege la contraseña como campo de solo escritura y la almacena cifrada.
    """

    # La contraseña solo se acepta en escritura y nunca se expone en respuestas JSON
    password = serializers.CharField(
        write_only=True,
        required=False,
        min_length=6,
        style={'input_type': 'password'},
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'password',
            'is_active',
            'date_joined',
        ]
        read_only_fields = ['id', 'date_joined']

    def validate(self, attrs):
        """Exige una contraseña obligatoria al crear un usuario nuevo."""
        if self.instance is None and not attrs.get('password'):
            raise serializers.ValidationError(
                {'password': 'La contraseña es obligatoria al crear un usuario.'}
            )
        return attrs

    def create(self, validated_data):
        """Crea el usuario cifrando su contraseña con el gestor estándar de Django."""
        password = validated_data.pop('password')
        usuario = User(**validated_data)
        usuario.set_password(password)
        usuario.save()
        return usuario

    def update(self, instance, validated_data):
        """Actualiza los datos del usuario y vuelve a cifrar la contraseña si se envía."""
        password = validated_data.pop('password', None)
        for atributo, valor in validated_data.items():
            setattr(instance, atributo, valor)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class PerfilUsuarioSerializer(serializers.ModelSerializer):
    """
    Serializador para consultar, crear y actualizar perfiles de estudiantes e instructores.
    """

    # Campo de solo lectura para mostrar el nombre de usuario sin requerir consultas extra
    usuario_username = serializers.ReadOnlyField(source='usuario.username')

    class Meta:
        model = PerfilUsuario
        fields = [
            'id',
            'usuario',
            'usuario_username',
            'rol',
            'biografia',
            'especialidad',
            'creado_en',
            'actualizado_en',
        ]
        read_only_fields = ['id', 'creado_en', 'actualizado_en']
