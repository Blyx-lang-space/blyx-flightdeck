const vscode = require('vscode');
const catalog = require('./catalog.json');
exports.activate = context => {
    context.subscriptions.push(vscode.commands.registerCommand('blyxFlightdeck.browse', async () => {
        const choices = catalog.map(tool => ({
            label: tool.slug, description: tool.group,
            iconPath: vscode.Uri.joinPath(context.extensionUri, 'birds', tool.slug + '.png'),
            detail: tool.description + ' Inputs: ' + tool.inputs.join(', ') + '. Outputs: ' + tool.outputs.join(', '),
        }));
        const choice = await vscode.window.showQuickPick(choices, {
            placeHolder: 'Choose a training or inference workflow', matchOnDescription: true, matchOnDetail: true
        });
        if (!choice) return;
        const file = vscode.Uri.joinPath(context.extensionUri, 'workflows', choice.label.replaceAll('-', '_') + '.blyx');
        const doc = await vscode.workspace.openTextDocument(file);
        await vscode.window.showTextDocument(doc);
    }));
};
