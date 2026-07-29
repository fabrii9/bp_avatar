# Buyer Persona Avatar (bp_avatar)

Módulo para **Odoo 19 CE** que extiende el módulo Contactos (`contacts`) con una
pestaña **«Buyer Persona»** en cada contacto: ficha estructurada del avatar del
comprador con rol en la decisión, dolores en cuatro niveles, disparadores de
compra, nivel de conciencia, calificación y comunicación, más un **% de
completitud calculado** sobre 15 campos clave.

Todo el texto visible está en español (es-AR).

## Contenido

- Pestaña «Buyer Persona» en el formulario del contacto (solo personas, no empresas)
- Pestaña «Buyer Persona» también en la oportunidad del CRM: refleja y edita
  la ficha del contacto vinculado (`partner_id`) — aparece al setear el contacto
- 3 catálogos configurables con datos iniciales, en Contactos → Configuración:
  - Segmentos buyer persona (`bp.segment`)
  - Disparadores de compra (`bp.trigger`)
  - Dolores típicos por segmento (`bp.pain`)
- Scoring: `% de completitud` (progressbar) y `Estado del avatar`
  (Vacío / Inicial / Perfilado / Completo), ambos calculados y almacenados
- Columnas nuevas en la lista de contactos (segmento, temperatura, fit ICP,
  completitud, próximo paso)
- Filtros (temperatura, fit ICP, estado del avatar, con disparadores, decisores
  finales), agrupaciones (segmento, temperatura, conciencia, estado, rol) y
  búsqueda por «sus palabras exactas» y dolor visible

Todos los campos nuevos en `res.partner` llevan prefijo `x_bp_`.

## Instalación

1. Copiar la carpeta `bp_avatar` al directorio de addons de Odoo
   (o agregar su ruta al `addons_path` del `odoo.conf`).
2. Reiniciar el servidor Odoo.
3. En Odoo: **Aplicaciones → Actualizar lista de aplicaciones**
   (requiere modo desarrollador).
4. Buscar **«Buyer Persona Avatar»** e instalar.
5. Recargar el navegador (`Cmd/Ctrl + Shift + R`).

## Uso

- Abrí un contacto **individual** (no empresa) → pestaña **Buyer Persona**.
- Configurá los catálogos en **Contactos → Configuración**.
- Filtrá y agrupá desde la vista de contactos.

## Limitaciones conocidas

- El dominio de «Dolores típicos» filtra el desplegable por el segmento elegido;
  las etiquetas ya cargadas se conservan si el segmento cambia.
- Los datos iniciales se cargan con `noupdate="1"`: editarlos/borrarlos desde la
  interfaz no se revierte en actualizaciones del módulo.

## Licencia

LGPL-3
