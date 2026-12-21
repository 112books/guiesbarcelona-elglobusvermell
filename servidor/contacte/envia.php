<?php
/**
 * Formulari de contacte — Guies de Barcelona de El Globus Vermell
 *
 * Rep el POST de /contacte/ (vegeu themes/guiesbcn-elglobusvermell/layouts/contacte/list.html)
 * i envia el missatge a la bústia del projecte. Substitueix el fitxer que venia del
 * WordPress antic, que no s'havia auditat mai.
 *
 * Requisits del servidor: PHP >= 7.4 i mail() operatiu (sendmail o SMTP local).
 * Si el servidor no pot enviar correu, caldrà passar a SMTP autenticat (PHPMailer o
 * semblant) o a un servei extern.
 *
 * On va: aquest fitxer NO és dins de static/ a posta, perquè Hugo no el publiqui
 * (a GitHub Pages es serviria com a text). El dia del desplegament cal copiar-lo a
 * <document root>/contacte/envia.php, que és on apunta l'action del formulari.
 *
 * ATENCIÓ: aquest fitxer encara NO s'ha pogut passar per l'intèrpret (a la màquina
 * de Joan el PHP local està trencat). Abans de fer-lo servir a producció cal
 *   1) php -l envia.php
 *   2) provar-lo amb un POST de debò i comprovar que el correu arriba
 *   3) comprovar que el servidor té mail() operatiu (o canviar-ho a SMTP)
 *   4) comprovar que /contacte/ (la redirecció) és al mateix servidor: si el web és a
 *      GitHub Pages, cal fer l'action absolut cap al servidor
 *
 * Respostes: sempre una redirecció 303 cap a /contacte/ amb un paràmetre a la query,
 * que el formulari converteix en un avís accessible:
 *   ?enviat=1          el missatge s'ha enviat
 *   ?error=validacio   falta alguna dada o no és vàlida
 *   ?error=enviament   el correu no s'ha pogut enviar
 */

declare(strict_types=1);

// ── Configuració ────────────────────────────────────────────────────────────
const DESTINATARI  = 'info@elglobusvermell.org';
// Ha de ser una adreça del domini mateix: si no, molts filtres d'spam el rebutgen.
const REMITENT     = 'web@guiesbarcelona.elglobusvermell.org';
const URL_FORMULARI = '/contacte/';

const MAX_NOM       = 120;
const MAX_EMAIL     = 190;
const MAX_MISSATGE  = 4000;

// ── Utilitats ───────────────────────────────────────────────────────────────
function redirigeix(string $query): void
{
    header('Location: ' . URL_FORMULARI . ($query !== '' ? '?' . $query : ''), true, 303);
    exit;
}

function retalla(string $valor, int $max): string
{
    return function_exists('mb_substr')
        ? mb_substr($valor, 0, $max, 'UTF-8')
        : substr($valor, 0, $max);
}

function neteja_linia(string $valor, int $max): string
{
    // Treu salts de línia i caràcters de control: evita la injecció de capçaleres.
    $valor = str_replace(["\r", "\n", "\0"], ' ', $valor);
    $valor = trim(preg_replace('/\s+/u', ' ', $valor) ?? '');
    return retalla($valor, $max);
}

// ── Només POST ──────────────────────────────────────────────────────────────
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    redirigeix('');
}

// ── Trampa per a robots ─────────────────────────────────────────────────────
// El camp «web» és invisible per a les persones. Si arriba amb contingut, és un bot:
// li fem veure que tot ha anat bé i no enviem res.
if (!empty($_POST['web'])) {
    redirigeix('enviat=1');
}

// ── Validació ───────────────────────────────────────────────────────────────
$nom       = neteja_linia((string) ($_POST['nom'] ?? ''), MAX_NOM);
$email     = neteja_linia((string) ($_POST['email'] ?? ''), MAX_EMAIL);
$missatge  = trim((string) ($_POST['missatge'] ?? ''));
$rgpd      = (string) ($_POST['rgpd'] ?? '');
$tipus     = neteja_linia((string) ($_POST['tipus'] ?? 'contacte'), 60);

$missatge = retalla($missatge, MAX_MISSATGE);

if ($nom === '' || $missatge === '') {
    redirigeix('error=validacio');
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    redirigeix('error=validacio');
}
if ($rgpd !== 'on') {
    redirigeix('error=validacio');
}

// ── Enviament ───────────────────────────────────────────────────────────────
$assumpte = 'Web: ' . ($tipus !== '' && $tipus !== 'contacte' ? '[' . $tipus . '] ' : '') . $nom;

$cos = "Nom: {$nom}\n"
     . "Correu: {$email}\n"
     . "Tipus: {$tipus}\n"
     . "Data: " . date('Y-m-d H:i:s') . "\n"
     . "\n"
     . $missatge . "\n"
     . "\n-- \n"
     . "Enviat des del formulari de contacte del web\n"
     . "IP: " . (string) ($_SERVER['REMOTE_ADDR'] ?? 'desconeguda') . "\n";

$capcaleres = implode("\r\n", [
    'From: El Globus Vermell <' . REMITENT . '>',
    'Reply-To: ' . $email,
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-Mailer: PHP/' . PHP_VERSION,
]);

// El cos i l'assumpte poden portar accents: es codifiquen en UTF-8.
$assumpte_ok = '=?UTF-8?B?' . base64_encode($assumpte) . '?=';

$enviat = mail(DESTINATARI, $assumpte_ok, $cos, $capcaleres);

redirigeix($enviat ? 'enviat=1' : 'error=enviament');
