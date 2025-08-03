from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from io import BytesIO
import textwrap
import os
from django.conf import settings
import logging
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

logger = logging.getLogger(__name__)

class GenerateLetterView(APIView):

    def post(self, request):
        try:
            # Récupérer les données
            data = request.data
            nom = data.get('nom', '').strip()
            email = data.get('email', '').strip()
            telephone = data.get('telephone', '').strip()
            adresse = data.get('adresse', '').strip()
            destinataire = data.get('destinataire', '').strip()
            entreprise = data.get('entreprise', '').strip()
            adressePoste = data.get('adressePoste', '').strip()
            poste = data.get('poste', '').strip()
            parcours = data.get('parcours', '').strip()
            competences = data.get('competences', '').strip()
            motivation = data.get('motivation', '').strip()
            theme = data.get('theme', '#000000').strip()
            font = data.get('font', 'Montserrat').strip()
            model = data.get('model', 'emploi').strip()
            date = data.get('date', '').strip()
            format = data.get('format', 'pdf').strip()

            # Validation
            required_fields = ['nom', 'email', 'destinataire', 'entreprise', 'poste', 'parcours', 'competences']
            for field in required_fields:
                if not data.get(field):
                    logger.error(f"Champ requis manquant : {field}")
                    return Response({'error': f'Le champ {field} est requis.'}, status=status.HTTP_400_BAD_REQUEST)

            # Modèles de texte
            models = {
                'emploi': {
                    'intro': f'Madame, Monsieur,\n\nPar la présente, je vous adresse ma candidature pour le poste de {poste} au sein de {entreprise}. Fort(e) de mon expérience en {parcours}, je suis convaincu(e) de pouvoir contribuer efficacement à vos projets grâce à mes compétences en {competences}.',
                    'motivation': f'Au cours de mon parcours, j’ai développé des compétences approfondies en {competences}, notamment à travers des projets concrets. Ces compétences, combinées à mon engagement à intégrer une entreprise prestigieuse comme {entreprise}, me permettent d’envisager une collaboration fructueuse.',
                    'conclusion': f'Je serais honoré(e) de mettre mes compétences au service de {entreprise} et reste à votre disposition pour un entretien. Je vous prie d’agréer, Madame, Monsieur, l’expression de mes salutations distinguées.'
                },
                'stage': {
                    'intro': f'Madame, Monsieur,\n\nActuellement étudiant(e) en {parcours}, je souhaite intégrer {entreprise} pour un stage en tant que {poste}, une opportunité qui s’aligne parfaitement avec mes ambitions professionnelles.',
                    'motivation': f'Mes compétences en {competences}, acquises à travers mes études et projets pratiques, ainsi que ma détermination à apprendre, font de moi un(e) candidat(e) motivé(e) pour ce stage.',
                    'conclusion': f'Je serais enthousiaste à l’idée d’échanger avec vous lors d’un entretien pour discuter de ma contribution potentielle à {entreprise}. Veuillez agréer, Madame, Monsieur, l’expression de mes salutations distinguées.'
                },
                'autre': {
                    'intro': f'Madame, Monsieur,\n\nJe me permets de vous contacter pour manifester mon vif intérêt pour {poste} au sein de {entreprise}, une opportunité qui correspond pleinement à mes aspirations professionnelles.',
                    'motivation': f'Mon expérience en {parcours} m’a permis de développer des compétences solides en {competences}, que je souhaite mettre à profit pour relever les défis proposés par votre organisation.',
                    'conclusion': f'Je reste à votre disposition pour un entretien et vous remercie pour l’attention portée à ma candidature. Veuillez agréer, Madame, Monsieur, l’expression de mes salutations distinguées.'
                }
            }

            if format == 'pdf':
                # Vérifier le répertoire des polices
                font_path = os.path.join(settings.STATICFILES_DIRS[0], 'fonts')
                if not os.path.exists(font_path):
                    logger.error(f"Répertoire des polices introuvable : {font_path}")
                    return Response({'error': 'Répertoire des polices introuvable.'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

                # Enregistrer les polices
                try:
                    pdfmetrics.registerFont(TTFont('PlayfairDisplay', os.path.join(font_path, 'PlayfairDisplay-Regular.ttf')))
                    pdfmetrics.registerFont(TTFont('Montserrat', os.path.join(font_path, 'Montserrat-Regular.ttf')))
                    pdfmetrics.registerFont(TTFont('Lora', os.path.join(font_path, 'Lora-Regular.ttf')))
                except Exception as e:
                    logger.error(f"Erreur lors du chargement des polices : {str(e)}")
                    return Response({'error': 'Erreur lors du chargement des polices.'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

                # Créer le PDF
                buffer = BytesIO()
                c = canvas.Canvas(buffer, pagesize=A4)
                c.setLineWidth(0.5)
                margin = 20 * mm
                y = 270 * mm

                # Couleur d'accent
                try:
                    accent_color = colors.HexColor(theme)
                except:
                    accent_color = colors.black
                    logger.warning(f"Couleur invalide : {theme}, utilisation du noir par défaut.")

                # En-tête : Infos personnelles (gauche)
                c.setFont(font, 14)
                c.setFillColor(accent_color)
                c.drawString(margin, y, nom.upper())
                y -= 8 * mm
                c.setFont(font, 11)
                c.setFillColor(colors.black)
                if email:
                    c.drawString(margin, y, email)
                    y -= 5 * mm
                if telephone:
                    c.drawString(margin, y, telephone)
                    y -= 5 * mm
                if adresse:
                    for line in textwrap.wrap(adresse, 50):
                        c.drawString(margin, y, line)
                        y -= 5 * mm
                y -= 10 * mm

                # En-tête : Destinataire (droite)
                c.setFont(font, 11)
                c.drawRightString(190 * mm, y, destinataire)
                y -= 5 * mm
                c.drawRightString(190 * mm, y, entreprise)
                y -= 5 * mm
                if adressePoste:
                    for line in textwrap.wrap(adressePoste, 50):
                        c.drawRightString(190 * mm, y, line)
                        y -= 5 * mm
                c.drawRightString(190 * mm, y, f"Lomé, le {date}")
                y -= 15 * mm

                # Ligne décorative
                c.setStrokeColor(accent_color)
                c.line(margin, y, 190 * mm, y)
                y -= 10 * mm

                # Objet
                c.setFont(font, 12)
                c.setFillColor(accent_color)
                c.drawString(margin, y, f"Objet : Candidature pour {poste}")
                y -= 10 * mm

                # Corps
                c.setFillColor(colors.black)
                c.setFont(font, 11)
                for line in textwrap.wrap(models[model]['intro'], 80):
                    c.drawString(margin, y, line)
                    y -= 5 * mm
                y -= 5 * mm

                for line in textwrap.wrap(models[model]['motivation'], 80):
                    c.drawString(margin, y, line)
                    y -= 5 * mm
                y -= 5 * mm

                if motivation:
                    for line in textwrap.wrap(motivation, 80):
                        c.drawString(margin, y, line)
                        y -= 5 * mm
                    y -= 5 * mm

                for line in textwrap.wrap(models[model]['conclusion'], 80):
                    c.drawString(margin, y, line)
                    y -= 5 * mm
                y -= 15 * mm

                # Signature (alignée à droite)
                c.setFont(font, 11)
                c.drawRightString(190 * mm, y, "Cordialement,")
                y -= 10 * mm
                c.setFont(font, 14)
                c.drawRightString(190 * mm, y, nom)

                # Cadre décoratif
                c.setStrokeColor(accent_color)
                c.rect(15 * mm, 15 * mm, 180 * mm, 267 * mm, stroke=1, fill=0)

                c.showPage()
                c.save()

                buffer.seek(0)
                response = HttpResponse(content_type='application/pdf')
                response['Content-Disposition'] = f'attachment; filename=lettre_motivation_{nom}.pdf'
                response.write(buffer.getvalue())
                buffer.close()
                return response

            elif format == 'docx':
                # Créer un document Word
                doc = Document()
                doc.styles['Normal'].font.name = font
                doc.styles['Normal'].font.size = Pt(11)

                # En-tête
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run = p.add_run(nom.upper())
                run.font.size = Pt(14)
                try:
                    r, g, b = tuple(int(theme.lstrip('#')[i:i+2], 16) for i in (0, 2, 4))
                    run.font.color.rgb = RGBColor(r, g, b)
                except:
                    run.font.color.rgb = RGBColor(0, 0, 0)

                if email:
                    doc.add_paragraph(email)
                if telephone:
                    doc.add_paragraph(telephone)
                if adresse:
                    doc.add_paragraph(adresse)

                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                p.add_run(destinataire).font.size = Pt(11)
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                p.add_run(entreprise).font.size = Pt(11)
                if adressePoste:
                    p = doc.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                    p.add_run(adressePoste).font.size = Pt(11)
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                p.add_run(f"Lomé, le {date}").font.size = Pt(11)

                doc.add_paragraph()  # Espace
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                run = p.add_run(f"Objet : Candidature pour {poste}")
                run.font.size = Pt(12)
                try:
                    run.font.color.rgb = RGBColor(r, g, b)
                except:
                    run.font.color.rgb = RGBColor(0, 0, 0)

                doc.add_paragraph()  # Espace
                doc.add_paragraph(models[model]['intro'])
                doc.add_paragraph(models[model]['motivation'])
                if motivation:
                    doc.add_paragraph(motivation)
                doc.add_paragraph(models[model]['conclusion'])

                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                p.add_run("Cordialement,").font.size = Pt(11)
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                p.add_run(nom).font.size = Pt(14)

                # Sauvegarder le document
                buffer = BytesIO()
                doc.save(buffer)
                buffer.seek(0)
                response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
                response['Content-Disposition'] = f'attachment; filename=lettre_motivation_{nom}.docx'
                response.write(buffer.getvalue())
                buffer.close()
                return response

            else:
                return Response({'error': 'Format non supporté.'}, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            logger.error(f"Erreur lors de la génération du document : {str(e)}")
            return Response({'error': f'Erreur serveur : {str(e)}'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)